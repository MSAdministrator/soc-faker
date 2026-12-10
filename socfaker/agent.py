"""Faked data for a logging agent similar to Elastic's Winlogbeat."""

from __future__ import annotations

from .baseclass import BaseClass
from .computer import Computer


class Agent(BaseClass):
    """Simulate or fake data related to a logging agent, similar to Elastic's Winlogbeat.

    Attributes:
        ephemeral_id (str): A unique 8 character length hex ID.
        id (str): A unique 8 character length ID representing the agent ID
        name (str): The agent name
        type (str): The agent type, in this case the name of the beat
        version (str): Current beat version which is 7.8.0

    Returns:
        Agent: A Elastic beats agent
    """

    _agent_id: str | None = None

    @property
    def ephemeral_id(self) -> str:
        """A unique and random ephemeral ID that changes on each access.

        Returns:
            str: A unique 8 character length hex ID
        """
        return "".join([self.random.choice("0123456789ABCDEF") for _ in range(8)])

    @property
    def ephermeral_id(self) -> str:
        """Deprecated misspelled alias for :attr:`ephemeral_id`.

        Returns:
            str: A unique 8 character length hex ID
        """
        return self.ephemeral_id

    @property
    def id(self) -> str:
        """A static agent ID across the lifetime of the agent (per instance of this class).

        Returns:
            str: A static but unique 8 character length ID representing the agent ID
        """
        if not self._agent_id:
            self._agent_id = "".join([self.random.choice("0123456789ABCDEF") for x in range(8)])
        return self._agent_id

    @property
    def name(self) -> str:
        """A custom name of the agent.

        Returns:
            str: A custom name of the agent
        """
        return Computer().name

    @property
    def type(self) -> str:
        """The type of agent.

        Options are: 'filebeat', 'auditbeat', 'functionbeat',
                     'heartbeat', 'winlogbeat', 'packetbeat'

        Returns:
            str: A agent type
        """
        return self.random.choice(  # type: ignore[no-any-return]
            ["filebeat", "auditbeat", "functionbeat", "heartbeat", "winlogbeat", "packetbeat"]
        )

    @property
    def version(self) -> str:
        """The agent version.

        Returns:
            str: Currently set to a static value of 7.8.0
        """
        return "7.8.0"
