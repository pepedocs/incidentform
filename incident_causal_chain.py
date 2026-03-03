"""Simple incident causal chain system.

This module defines classes to model incident events and causal relationships,
and includes two examples demonstrating three events in sequence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Event:
    """A single event in an incident timeline."""

    name: str
    timestamp: Optional[str] = None
    details: Optional[str] = None


@dataclass
class Incident:
    """An incident with an ordered timeline of events."""

    name: str
    events: List[Event] = field(default_factory=list)

    def add_event(self, event: Event) -> None:
        """Append an event to the incident timeline."""
        self.events.append(event)


class CausalChain:
    """Stores directed causal links between events in an incident."""

    def __init__(self, incident: Incident) -> None:
        self.incident = incident
        self._causes: Dict[str, str] = {}  # effect_name -> cause_name

    def link_cause(self, cause: Event, effect: Event) -> None:
        """Record that one event causes another event."""
        self._causes[effect.name] = cause.name

    def cause_of(self, event: Event) -> Optional[str]:
        """Return the name of the direct cause of an event, if known."""
        return self._causes.get(event.name)

    def causal_sequence(self) -> List[str]:
        """Return events in timeline order annotated with direct causes."""
        sequence: List[str] = []
        for event in self.incident.events:
            cause = self.cause_of(event)
            if cause:
                sequence.append(f"{cause} -> {event.name}")
            else:
                sequence.append(event.name)
        return sequence


# Example 1: A causes B, and B causes C.
def example_simple_abc() -> CausalChain:
    incident = Incident(name="Example 1: Basic causality")

    event_a = Event(name="A")
    event_b = Event(name="B")
    event_c = Event(name="C")

    incident.add_event(event_a)
    incident.add_event(event_b)
    incident.add_event(event_c)

    chain = CausalChain(incident)
    chain.link_cause(event_a, event_b)
    chain.link_cause(event_b, event_c)
    return chain


# Example 2: Failure incident timeline with explicit causality.
def example_failure_incident() -> CausalChain:
    incident = Incident(name="Payment API outage")

    config_error = Event(
        name="Bad deployment configuration",
        timestamp="09:00",
        details="A misconfigured timeout was deployed to production.",
    )
    db_overload = Event(
        name="Database saturation",
        timestamp="09:05",
        details="Queries piled up and max connections were reached.",
    )
    service_failure = Event(
        name="Checkout failures",
        timestamp="09:08",
        details="Payment requests timed out and users could not complete purchases.",
    )

    incident.add_event(config_error)
    incident.add_event(db_overload)
    incident.add_event(service_failure)

    chain = CausalChain(incident)
    chain.link_cause(config_error, db_overload)
    chain.link_cause(db_overload, service_failure)
    return chain


def print_chain(chain: CausalChain) -> None:
    print(f"\nIncident: {chain.incident.name}")
    for item in chain.causal_sequence():
        print(f" - {item}")


if __name__ == "__main__":
    print_chain(example_simple_abc())
    print_chain(example_failure_incident())
