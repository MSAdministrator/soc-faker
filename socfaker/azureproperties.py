"""Common properties shared across Microsoft Azure fake data classes."""

from __future__ import annotations

from typing import ClassVar

from .baseclass import BaseClass


class AzureProperties(BaseClass):
    """Class containing common properties for Microsoft Azure.

    Returns:
        AzureProperties: A object containing common properties for Microsoft Azure
    """

    __LOCATION_LIST: ClassVar[list[str]] = [
        "eastasia",
        "southeastasia",
        "centralus",
        "eastus",
        "eastus2",
        "westus",
        "northcentralus",
        "southcentralus",
        "northeurope",
        "westeurope",
        "japanwest",
        "japaneast",
        "brazilsouth",
        "australiaeast",
        "australiasoutheast",
        "southindia",
        "centralindia",
        "westindia",
        "canadacentral",
        "canadaeast",
        "uksouth",
        "ukwest",
        "westcentralus",
        "westus2",
        "koreacentral",
        "koreasouth",
        "francecentral",
        "francesouth",
        "australiacentral",
        "australiacentral2",
        "southafricanorth",
        "southafricawest",
    ]

    @property
    def location(self) -> str:
        """A location based on Microsoft Azure available locations.

        Returns:
            str: Returns a Azure location
        """
        return self.random.choice(self.__LOCATION_LIST)  # type: ignore[no-any-return]

    @property
    def network_zone(self) -> str:
        """Network zone type in Microsoft Azure.

        Returns:
            str: Returns a random type for a network zone in Azure
        """
        return self.random.choice(["Internal", "InternetFacing", "External"])  # type: ignore[no-any-return]

    @property
    def score(self) -> int:
        """A random Azure secure score value.

        Returns:
            int: Returns a random score value
        """
        score_list = []
        for _x in range(15):
            score_list.append(self.random.randint(1, 10) * 10)
        return self.random.choice(score_list)  # type: ignore[no-any-return]

    @property
    def vm_name(self) -> str:
        """A Azure VM Name.

        Returns:
            str: Returns a random Azure VM name
        """
        from .computer import Computer

        return Computer().name

    @property
    def resource_group_name(self) -> str:
        """Resource Group Name in Azure.

        Returns:
            str: Returns a three-word Resource Group name for Microsoft Azure
        """
        from .words import Words

        word_list = Words().get()
        return f"{self.random.choice(word_list)}_{self.random.choice(word_list)}_{self.random.choice(word_list)}"

    @property
    def resource_group_id(self) -> str:
        """Resource Group ID.

        Returns:
            str: Returns a random resource group ID (GUID)
        """
        return str(self.uuid.uuid4())
