"""An Azure RM Python Pulumi program"""

import pulumi
import pulumi_azure_native as azure_native

config = pulumi.Config()
azure_config = config.require_object("azure-config")
naming_config = azure_config["naming"]

resource_group = azure_native.resources.ResourceGroup("resourceGroup",
    resource_group_name=naming_config["resourceGroup"],
    location=azure_config["region"]["code"])

app_service_plan = azure_native.web.AppServicePlan("appServicePlan",
    resource_group_name=resource_group.name,
    kind="linux",
    reserved=True,
    location=resource_group.location,
    name=naming_config["appServicePlan"],
    sku=azure_native.web.SkuDescriptionArgs(
        name="B1",
        tier="Basic",
        capacity=1
    ))
