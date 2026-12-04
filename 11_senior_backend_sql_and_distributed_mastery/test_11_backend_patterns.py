"""Runnable Senior Backend & Distributed Patterns (with line-by-line beginner explanations)."""  # _purpose: Pure-Python implementations of Circuit Breaker, Backoff+Jitter, Transactional Outbox, and Controller->Service->Repository.

from dataclasses import dataclass  # _purpose: Clean DTO and OutboxEvent data containers.
import random  # _purpose: Random uniform jitter prevents synchronized retry storms.
from typing import Callable, Protocol  # _purpose: Structural Repository interface + injectable clock/sleep callbacks.
import unittest  # _purpose: Built-in unit testing framework.


class CircuitBreakerOpenError(RuntimeError):  # _purpose: Typed domain error raised immediately when circuit breaker is OPEN.
    pass  # _purpose: Inherits RuntimeError cleanly.


class CircuitBreaker:  # _purpose: Prevents cascading failures when a downstream service (DB, Razorpay, LLM API) is unhealthy.
    def __init__(  # _purpose: Configure failure threshold, cooldown duration, and injectable clock.
        self,  # _purpose: Instance reference.
        failure_threshold: int = 3,  # _purpose: Consecutive failures required to trip circuit to OPEN.
        recovery_timeout: float = 10.0,  # _purpose: Seconds to fail-fast before testing recovery in HALF_OPEN.
        clock: Callable[[], float] = lambda: 0.0,  # _purpose: Injectable monotonic clock for deterministic testing.
    ) -> None:  # _purpose: Constructor returns `None`.
        self.failure_threshold = failure_threshold  # _purpose: Store failure threshold.
        self.recovery_timeout = recovery_timeout  # _purpose: Store cooldown window.
        self._clock = clock  # _purpose: Save clock helper.
        self.state = "CLOSED"  # _purpose: Starts healthy (`CLOSED`).
        self.failures = 0  # _purpose: Count consecutive errors.
        self.opened_at = 0.0  # _purpose: Timestamp when breaker tripped OPEN.

    def call(self, fn: Callable[[], object]) -> object:  # _purpose: Execute `fn()` guarded by circuit breaker state transitions.
        now = self._clock()  # _purpose: Read current time.
        if self.state == "OPEN":  # _purpose: Currently tripping fast-fail.
            if now - self.opened_at >= self.recovery_timeout:  # _purpose: Cooldown elapsed -> allow one probe request (`HALF_OPEN`).
                self.state = "HALF_OPEN"  # _purpose: Enter probe state.
            else:  # _purpose: Still inside cooldown -> reject without calling downstream!
                raise CircuitBreakerOpenError("Circuit is OPEN; failing fast")  # _purpose: Protect downstream service.
        try:  # _purpose: Attempt protected call.
            res = fn()  # _purpose: Invoke downstream operation.
        except Exception:  # _purpose: Downstream call failed.
            self.failures += 1  # _purpose: Increment failure count.
            if self.state == "HALF_OPEN" or self.failures >= self.failure_threshold:  # _purpose: Probe failed OR consecutive failures reached threshold -> trip OPEN!
                self.state = "OPEN"  # _purpose: Open circuit.
                self.opened_at = now  # _purpose: Record trip timestamp.
            raise  # _purpose: Re-raise original error to caller.
        self.failures = 0  # _purpose: Success resets failure streak.
        self.state = "CLOSED"  # _purpose: Close circuit (promotes `HALF_OPEN -> CLOSED`).
        return res  # _purpose: Return downstream result.


def retry_with_full_jitter(  # _purpose: Retry transient errors with capped Exponential Backoff + Full Jitter.
    fn: Callable[[], object],  # _purpose: Idempotent operation to attempt.
    max_attempts: int = 3,  # _purpose: Total attempts before giving up.
    base_delay: float = 0.1,  # _purpose: Base backoff seconds.
    max_delay: float = 2.0,  # _purpose: Upper cap on sleep duration.
    sleep_fn: Callable[[float], None] = lambda _s: None,  # _purpose: Injectable sleep callback for instant unit tests.
    rand_fn: Callable[[float, float], float] = random.uniform,  # _purpose: Injectable random function for deterministic verification.
) -> object:  # _purpose: Return result of `fn()` on first success.
    for attempt in range(max_attempts):  # _purpose: Attempt `0 .. max_attempts - 1`.
        try:  # _purpose: Execute operation.
            return fn()  # _purpose: Success -> return immediately.
        except Exception:  # _purpose: Transient failure caught.
            if attempt == max_attempts - 1:  # _purpose: Exhausted all retries -> propagate final error!
                raise  # _purpose: Re-raise.
            cap = min(max_delay, base_delay * (2**attempt))  # _purpose: Exponential window `base * 2^attempt` capped at `max_delay`.
            sleep_fn(rand_fn(0.0, cap))  # _purpose: Full jitter spreads retries uniformly over `[0, cap]`.
    raise RuntimeError("Unreachable")  # _purpose: Defensive fallback.


@dataclass(frozen=True)  # _purpose: Immutable Outbox event saved atomically alongside domain DB writes.
class OutboxEvent:  # _purpose: Event persisted in `outbox_events` table before async broker publish.
    event_id: str  # _purpose: Unique UUID used by consumers for idempotent deduplication.
    topic: str  # _purpose: Kafka/SQS destination topic.
    payload: dict[str, object]  # _purpose: Serialized event body.


class ApiError(Exception):  # _purpose: Consistent structured error matching `{statusCode, message, errorCode}`.
    def __init__(self, status_code: int, message: str, error_code: str) -> None:  # _purpose: Store HTTP status, message, and machine code.
        super().__init__(message)  # _purpose: Initialize base Exception.
        self.status_code = status_code  # _purpose: HTTP status (400, 404, 409, 422, etc.).
        self.message = message  # _purpose: Human-readable message.
        self.error_code = error_code  # _purpose: Stable machine error code for frontend/clients.

    def to_dict(self) -> dict[str, object]:  # _purpose: Serialize error into standard JSON response body.
        return {"statusCode": self.status_code, "message": self.message, "errorCode": self.error_code}  # _purpose: Consistent API error envelope.


class BookingRepository(Protocol):  # _purpose: Repository abstraction: handles ONLY data persistence (zero business rules!).
    def is_slot_taken(self, slot_id: str) -> bool: ...  # _purpose: Check whether `slot_id` is already booked.
    def save_booking_with_outbox(self, booking_id: str, slot_id: str, event: OutboxEvent) -> None: ...  # _purpose: Atomic DB write + outbox record.


class InMemoryBookingRepo:  # _purpose: Concrete Repository implementation used for unit testing.
    def __init__(self) -> None:  # _purpose: Initialize in-memory tables.
        self.bookings: dict[str, str] = {}  # _purpose: `slot_id -> booking_id`.
        self.outbox: list[OutboxEvent] = []  # _purpose: Simulated `outbox_events` table.

    def is_slot_taken(self, slot_id: str) -> bool:  # _purpose: Check slot occupancy.
        return slot_id in self.bookings  # _purpose: O(1) lookup.

    def save_booking_with_outbox(self, booking_id: str, slot_id: str, event: OutboxEvent) -> None:  # _purpose: Persist booking + outbox atomically.
        self.bookings[slot_id] = booking_id  # _purpose: Save booking.
        self.outbox.append(event)  # _purpose: Append outbox event in same logical transaction.


class BookingService:  # _purpose: Service Layer: owns ALL business validation, conflict checks, and outbox event creation.
    def __init__(self, repo: BookingRepository) -> None:  # _purpose: Inject repository dependency (Dependency Inversion!).
        self.repo = repo  # _purpose: Store repository reference.

    def create_booking(self, booking_id: str, slot_id: str) -> dict[str, object]:  # _purpose: Validate slot availability and persist booking + event.
        if not slot_id.strip():  # _purpose: Business validation check -> 422.
            raise ApiError(422, "slot_id cannot be blank", "INVALID_SLOT")  # _purpose: Raise structured 422 error.
        if self.repo.is_slot_taken(slot_id):  # _purpose: Prevent double-booking -> 409 Conflict!
            raise ApiError(409, "Slot already booked", "SLOT_ALREADY_BOOKED")  # _purpose: Raise structured 409 error.
        event = OutboxEvent(event_id=f"evt_{booking_id}", topic="booking.created", payload={"booking_id": booking_id, "slot_id": slot_id})  # _purpose: Build outbox event.
        self.repo.save_booking_with_outbox(booking_id, slot_id, event)  # _purpose: Save atomically via Repository.
        return {"booking_id": booking_id, "slot_id": slot_id, "status": "CONFIRMED"}  # _purpose: Return confirmation payload.


class BookingController:  # _purpose: Thin Controller Layer: maps DTO input -> Service -> HTTP status + consistent error JSON.
    def __init__(self, service: BookingService) -> None:  # _purpose: Inject `BookingService`.
        self.service = service  # _purpose: Store service reference.

    def post_booking(self, body: dict[str, str]) -> tuple[int, dict[str, object]]:  # _purpose: Handle `POST /api/v1/bookings`.
        if "booking_id" not in body or "slot_id" not in body:  # _purpose: Boundary DTO validation -> 400 Bad Request.
            return 400, ApiError(400, "booking_id and slot_id are required", "VALIDATION_ERROR").to_dict()  # _purpose: Reject malformed request.
        try:  # _purpose: Delegate business logic to Service.
            result = self.service.create_booking(body["booking_id"], body["slot_id"])  # _purpose: Call Service.
            return 201, result  # _purpose: Return `201 Created` on success.
        except ApiError as err:  # _purpose: Catch typed domain errors cleanly without leaking stack traces.
            return err.status_code, err.to_dict()  # _purpose: Return consistent error payload.


class TestBackendPatterns(unittest.TestCase):  # _purpose: Unit tests verifying Circuit Breaker, Backoff+Jitter, Outbox, and 3-Layer API.
    def test_circuit_breaker_lifecycle(self):  # _purpose: Verify CLOSED -> OPEN -> HALF_OPEN -> CLOSED state transitions.
        now = {"t": 0.0}  # _purpose: Simulated clock state.
        cb = CircuitBreaker(failure_threshold=2, recovery_timeout=5.0, clock=lambda: now["t"])  # _purpose: Trips after 2 failures; recovers after 5s.

        def fail():  # _purpose: Helper simulating failing external call.
            raise ConnectionError("timeout")  # _purpose: Raise transient network error.

        with self.assertRaises(ConnectionError):  # _purpose: Failure 1 keeps circuit CLOSED.
            cb.call(fail)  # _purpose: Attempt 1.
        self.assertEqual(cb.state, "CLOSED")  # _purpose: Still closed.
        with self.assertRaises(ConnectionError):  # _purpose: Failure 2 trips circuit OPEN!
            cb.call(fail)  # _purpose: Attempt 2.
        self.assertEqual(cb.state, "OPEN")  # _purpose: Breaker is now OPEN.
        with self.assertRaises(CircuitBreakerOpenError):  # _purpose: Immediate call fails fast without calling `fn`.
            cb.call(lambda: "ok")  # _purpose: Blocked by OPEN circuit.
        now["t"] = 5.0  # _purpose: Advance past 5s recovery timeout.
        self.assertEqual(cb.call(lambda: "recovered"), "recovered")  # _purpose: Probe succeeds -> circuit transitions HALF_OPEN -> CLOSED!
        self.assertEqual(cb.state, "CLOSED")  # _purpose: Breaker restored to healthy CLOSED.

    def test_retry_with_full_jitter(self):  # _purpose: Verify exponential backoff sleeps and stops on success.
        attempts = {"n": 0}  # _purpose: Count invocations.
        sleeps: list[float] = []  # _purpose: Record backoff delays.

        def flaky():  # _purpose: Fails twice then succeeds on 3rd attempt.
            attempts["n"] += 1  # _purpose: Increment attempt counter.
            if attempts["n"] < 3:  # _purpose: Fail first 2 times.
                raise TimeoutError("503")  # _purpose: Simulated transient failure.
            return "done"  # _purpose: Succeed on attempt 3.

        out = retry_with_full_jitter(flaky, max_attempts=3, base_delay=0.1, sleep_fn=sleeps.append, rand_fn=lambda _lo, hi: hi)  # _purpose: Run retries with deterministic max-jitter spy.
        self.assertEqual(out, "done")  # _purpose: Returned final success value.
        self.assertEqual(sleeps, [0.1, 0.2])  # _purpose: Slept `0.1 * 2^0 = 0.1` then `0.1 * 2^1 = 0.2`.

    def test_controller_service_repo_and_outbox(self):  # _purpose: Verify 201 create, 400 validation, 422 business rule, 409 conflict, and Outbox event.
        repo = InMemoryBookingRepo()  # _purpose: Instantiate repository.
        ctrl = BookingController(BookingService(repo))  # _purpose: Wire `Controller -> Service -> Repository`.

        self.assertEqual(ctrl.post_booking({})[0], 400)  # _purpose: Missing fields -> 400.
        self.assertEqual(ctrl.post_booking({"booking_id": "b1", "slot_id": "  "})[0], 422)  # _purpose: Blank slot -> 422.
        status, body = ctrl.post_booking({"booking_id": "b1", "slot_id": "slot_9am"})  # _purpose: Valid booking -> 201.
        self.assertEqual(status, 201)  # _purpose: Created.
        self.assertEqual(body["status"], "CONFIRMED")  # _purpose: Confirmed status.
        self.assertEqual(len(repo.outbox), 1)  # _purpose: Outbox event recorded atomically.
        self.assertEqual(repo.outbox[0].topic, "booking.created")  # _purpose: Outbox topic matches.

        conflict_status, conflict_body = ctrl.post_booking({"booking_id": "b2", "slot_id": "slot_9am"})  # _purpose: Double booking same slot!
        self.assertEqual(conflict_status, 409)  # _purpose: Conflict status code.
        self.assertEqual(conflict_body["errorCode"], "SLOT_ALREADY_BOOKED")  # _purpose: Consistent error envelope.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Execute all Senior Backend unit tests.
