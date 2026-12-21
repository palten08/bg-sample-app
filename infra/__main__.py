"""An Azure RM Python Pulumi program"""

import pulumi
import pulumi_azure_native as azure_native

config = pulumi.Config()
azure_config = config.require_object("azure-config")
naming_config = azure_config["naming"]

resource_group = azure_native.resources.ResourceGroup("resourceGroup",
    resource_group_name=naming_config["resourceGroup"],
    location=azure_config["region"])

virtual_network = azure_native.network.VirtualNetwork("virtualNetwork",
    address_space={
        "address_prefixes": ["10.0.0.0/16"],
    },
    flow_timeout_in_minutes=10,
    location=azure_config["region"],
    resource_group_name=resource_group.name,
    virtual_network_name=naming_config["vnet"]
    )