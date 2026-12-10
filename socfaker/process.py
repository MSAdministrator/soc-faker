"""Faked data with properties about a process on a system."""

from __future__ import annotations

from .baseclass import BaseClass


class Process(BaseClass):
    """The Process class contains properties about a process on a system.

    Returns:
        Process: An object with properties common to Processes
    """

    _agent_id: str | None = None
    _args: list[str] = []  # noqa: RUF012 (setter reassigns via instance)

    @property
    def args(self) -> str:
        """The arguments of a process.

        Returns:
            str: A space separated string of process arguments
        """
        if not self._args:
            # then we need to generate args
            for item in ["-v", "-g", "-f", "--run"]:
                self._args.append(item)
        if not isinstance(self._args, list):
            self._args = [self._args]
        return " ".join(list(self._args))

    @args.setter
    def args(self, value: list[str] | None) -> None:
        if value:
            self._args = value
        else:
            self._args = []

    @property
    def args_count(self) -> int:
        """The number of arguments of a process.

        Returns:
            int: The count of process arguments
        """
        return len(self._args)

    @property
    def command_line(self) -> str:
        """The command line of a process.

        Returns:
            str: The process command line
        """
        return "".join(x for x in self.args)

    @property
    def executable(self) -> str:
        """The executable of a process.

        Returns:
            str: The process executable
        """
        return self.args[0]

    @property
    def name(self) -> None:
        """The name of a process.

        Returns:
            None: Not currently implemented
        """
        pass

    @property
    def pid(self) -> int:
        """The process ID.

        Returns:
            int: A random process ID
        """
        return self.random.randint(0, 9999)  # type: ignore[no-any-return]

    @property
    def thread_id(self) -> int:
        """The thread ID of a process.

        Returns:
            int: The process thread ID
        """
        return self.pid
