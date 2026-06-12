#!/usr/bin/env python3
"""Fetch the latest official Azure icons (maskati/azure-icons mirrors the live
Azure portal set daily) into icons/svg/. Re-run any time to refresh."""
import os
import sys
import urllib.request

# key -> path in maskati/azure-icons (portal extension naming)
ICONS = {
    "sentinel":  "svg/Microsoft_Azure_Security_Insights/SecurityInsightsDashboard.svg",
    "entra-id":  "svg/Microsoft_AAD_IAM/AzureActiveDirectory.svg",
    "key-vault": "svg/Microsoft_Azure_KeyVault/KeyVault.svg",
    "dce":       "svg/Microsoft_Azure_Monitoring/DataCollectionEndpoints.svg",
    "dcr":       "svg/Microsoft_Azure_Monitoring/DataCollectionRules.svg",
    "monitor":   "svg/Microsoft_Azure_Monitoring/AzureMonitoring.svg",
    "log-analytics": "svg/Microsoft_OperationsManagementSuite_Workspace/Workspace.svg",
    "logic-apps":    "svg/Microsoft_Azure_EMA/Workflow.svg",
    "devops":    "svg/Microsoft_Azure_Resources/AzureDevOps.svg",
    "arc":       "svg/Microsoft_Azure_ArcCenterUX/AzureArcCenter.svg",
    "event-hubs":    "svg/Microsoft_Azure_EventHub/EventHub.svg",
    "defender-iot":  "svg/Microsoft_Azure_IoT_Defender/IoTDefender.svg",
    "expressroute":  "svg/Microsoft_Azure_HybridNetworking/ExpressRoute.svg",
    "azure-firewall": "svg/Microsoft_Azure_HybridNetworking/CloudNativeFirewall.svg",
    "vnet":          "svg/Microsoft_Azure_Network/VirtualNetwork.svg",
    "bastion":       "svg/Microsoft_Azure_HybridNetworking/BastionHost.svg",
    "ampls":         "svg/AppInsightsExtension/PrivateLinkScope.svg",
    "private-link":  "svg/Microsoft_Azure_Network/PrivateLinkService.svg",
    "aks":           "svg/Microsoft_Azure_ContainerService/ManagedClusters.svg",
    "vm":            "svg/Microsoft_Azure_Compute/VirtualMachine.svg",
    "webapp":        "svg/WebsitesExtension/Webapp.svg",
    "sql-mi":        "svg/SqlAzureExtension/ManagedInstance.svg",
    "activity-log":  "svg/Microsoft_Azure_ActivityLog/ActivityLogAsset.svg",
}
BASE = "https://raw.githubusercontent.com/maskati/azure-icons/{branch}/{path}"

def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
    os.makedirs(out, exist_ok=True)
    failed = []
    for key, path in ICONS.items():
        dest = os.path.join(out, f"{key}.svg")
        data = None
        for branch in ("main", "master"):
            try:
                with urllib.request.urlopen(BASE.format(branch=branch, path=path), timeout=60) as r:
                    data = r.read()
                break
            except Exception:
                continue
        if data and b"<svg" in data[:300].lower():
            open(dest, "wb").write(data)
            print(f"ok   {key:14s} {len(data):6d} B")
        else:
            failed.append(key)
            print(f"FAIL {key}")
    if failed:
        sys.exit(f"failed: {failed}")

if __name__ == "__main__":
    main()
