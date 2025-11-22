# Google Cloud release notes

**URL**: https://docs.cloud.google.com/release-notes

**Author**: 

![Image]()

---

[Skip to main content](https://docs.cloud.google.com/docs.cloud.google.com#main-content)

`/`

[Console](https://console.cloud.google.com/)

- English
- Deutsch
- Español – América Latina
- Français
- Português – Brasil
- 中文 – 简体
- 日本語
- 한국어

Sign in

- [Documentation](https://docs.cloud.google.com/docs)

[Start free](https://console.cloud.google.com/freetrial)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)

Send feedback

# Google Cloud release notes Stay organized with collections Save and categorize content based on your preferences.

The following release notes cover the most recent changes over the last 60 days.
For a comprehensive list of product-specific release notes, see the
[individual product release note pages](https://docs.cloud.google.com/release-notes/all).

You can also see and filter all release notes in the
[Google Cloud console](https://console.cloud.google.com/release-notes) or you
can programmatically access release notes in
[BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table).

To get the latest product updates delivered to you, add the URL of this page to your
[feed\
reader](https://wikipedia.org/wiki/Comparison_of_feed_aggregators), or add the
[feed URL](https://docs.cloud.google.com/feeds/gcp-release-notes.xml) directly.

## October 16, 2025

**Apigee API hub**

**Create and manage API operations in the UI**

You can now create and manage API operations for your API versions from the **API details** page in the Google Cloud console.

For more information, see [Manage operations](https://cloud.google.com/apigee/docs/apihub/manage-operations).

**Apigee APIM Operator**

On October 16, 2025, we released an updated version of Apigee (1-16-0-apigee-3).

| Bug ID | Description |
| --- | --- |
| **442501403** | **Fixed an issue that caused incorrect target latency metrics in Apigee Analytics when a TargetEndpoint is configured with a.** |
| **437999897** | **Reduced the log level for failed geo IP lookups to address excessive log messages for private IP addresses.** |
| **436323210** | **Fixed ingress cert keys to allow both `tls.key`/ `key` and `tls.crt`/ `cert`.** |
| **N/A** | **Updates to security infrastructure and libraries.** |

| Bug ID | Description |
| --- | --- |
| **440419558, 433759657** | **Security fix for Apigee infrastructure.** This addresses the following vulnerabilities: - [CVE-2025-22868](https://nvd.nist.gov/vuln/detail/CVE-2025-22868) - [CVE-2025-48924](https://nvd.nist.gov/vuln/detail/CVE-2025-48924) |

**Apigee X**

On October 16, 2025, we released an updated version of Apigee (1-16-0-apigee-3).

| Bug ID | Description |
| --- | --- |
| **442501403** | **Fixed an issue that caused incorrect target latency metrics in Apigee Analytics when a TargetEndpoint is configured with a.** |
| **437999897** | **Reduced the log level for failed geo IP lookups to address excessive log messages for private IP addresses.** |
| **436323210** | **Fixed ingress cert keys to allow both `tls.key`/ `key` and `tls.crt`/ `cert`.** |
| **N/A** | **Updates to security infrastructure and libraries.** |

| Bug ID | Description |
| --- | --- |
| **440419558, 433759657** | **Security fix for Apigee infrastructure.** This addresses the following vulnerabilities: - [CVE-2025-22868](https://nvd.nist.gov/vuln/detail/CVE-2025-22868) - [CVE-2025-48924](https://nvd.nist.gov/vuln/detail/CVE-2025-48924) |

**BigQuery**

The following features are now [generally available](https://cloud.google.com/products/#product-launch-stages) (GA) in BigQuery Studio:

- To streamline resource discovery and access, the [left Explorer\
pane](https://docs.cloud.google.com/bigquery/docs/bigquery-web-ui#explorer_panel) has been reorganized
into three sections: Explorer, Classic Explorer, and Git repository. You can
still use the Classic Explorer, which provides the complete resources tree.

- In the Explorer pane, you can use the [search\
feature](https://docs.cloud.google.com/bigquery/docs/bigquery-web-ui#explorer_pane) to find BigQuery
resources in your organization. The results appear in a new tab in the
details pane. You can use filters to narrow your search.

- You can access job histories by clicking [Job\
history](https://docs.cloud.google.com/bigquery/docs/managing-jobs) in the Explorer pane. A new tab opens
that displays a list of job histories. BigQuery Studio no longer has a
bottom pane for job history.

- To reduce tab proliferation, clicking a resource opens it within the same
tab. To open the resource in a separate tab, press `Ctrl` (or
`Command` on macOS) and click the resource. To prevent the current
tab from getting its content replaced, double-click the tab. The name
changes from italicized to regular font. If you still
lose your resource, you can click tab\_recent Recent tabs in the
details pane to find the resource.

- You can use breadcrumbs to navigate through different tabs and
resources in the details pane.

- In the Home tab, the [What's new section](https://docs.cloud.google.com/bigquery/docs/bigquery-web-ui#welcome_tab)
contains a list of new capabilities and changes to the BigQuery Studio.

- The notebook action bar is consolidated by default to give you more screen
space for writing code.


You can now access repositories by clicking Repositories in the Explorer pane.
A new tab opens that displays a list of repositories. The Explorer pane no
longer has a bottom pane for repositories. When you open a workspace in a
repository, it opens in the Git repository pane in the left pane. These
features are available in BigQuery Studio in
[preview](https://cloud.google.com/products/#product-launch-stages).

**Cloud Service Mesh**

The promotion of [1.21 to the Rapid release channel](https://cloud.google.com/service-mesh/docs/release-notes#May_06_2025) included upstream breaking changes to [ExternalName](https://istio.io/latest/news/releases/1.21.x/announcing-1.21/upgrade-notes/#externalname-support-changes) and [auto-sni](https://istio.io/latest/news/releases/1.21.x/announcing-1.21/upgrade-notes/#default-value-of-the-feature-flag-enable_auto_sni-to-true) when using the `ISTIOD` [implementation](https://cloud.google.com/service-mesh/docs/check-control-plane-implementation). After considering the impact on customers, we have decided to restore the previous behavior from 1.20 and earlier for managed Cloud Service Mesh clusters using the `ISTIOD` implementation to match Rapid clusters using the `TRAFFIC_DIRECTOR` implementation. These changes are rolling out to the Rapid release channel in version 1.21.5-asm.55 or later.

- If you are using an `ExternalName` service in the Rapid channel without a port description, the `ExternalName` service will not be translated into `Cluster` in the Envoy configuration. If the `ExternalName` service is a destination of `VirtualService` or `ExternalName` service is used with `REGISTRY_ONLY` mode, you must specify the port in the service like in 1.20 and earlier.

- If you have an external service multiplexing traffic based on SNI but the corresponding `DestinationRule` doesn't have an explicit SNI, you must [set SNI properly](https://cloud.google.com/service-mesh/docs/troubleshooting/troubleshoot-security#explicit_sni_setup).


**Compute Engine**

Starting with SUSE Linux Enterprise Server (SLES) 16, including variants for SAP,
the default file system for the root partition ( `/`) is [Btrfs](https://en.wikipedia.org/wiki/Btrfs)
changing from the previous default of XFS. For more information, see [File systems in SLES](https://documentation.suse.com/sles/15-SP7/html/SLES-all/cha-filesystems.html#sec-filesystems-major-btrfs-suse)
in the SUSE documentation.

**Config Connector**

Config Connector version 1.137.0 is now available.

New Beta Resources (Direct Reconciler):

- `DocumentAIProcessorVersion`
- `EssentialContactsContact`
- `BigQueryBigLakeTable`
- `BackupDRBackupPlan`

New Alpha Resources (Direct Reconciler):

- `BigtableMaterializedView`

New Fields:

- `BigtableMaterializedView`: Added `spec.sourceTableRef` and `spec.definition`.
- `BackupDRBackupPlan`: Added `spec.backupConfig.retentionPeriodDays` and `spec.backupConfig.backupWindow`.
- `MemorystoreInstance`: Added support for `MEMCACHE` and `REDIS` instance types.

Reconciliation Improvements:

- Enabled opt-in for IAM partial policy management.
- Enabled server-side apply for KMS resources.
- Improved reconciliation for `BigtableLogicalView` by using deep reflection.
- Improved reconciliation for `FirestoreDatabase` with identity pattern and export support.
- Improved reconciliation for `RunJob` with export support.
- Unified `ComputeTargetTCPProxy` direct API and controller.

Bug Fixes:

- Fixed an issue where `ComputeBackendService` backends were not sorted.
- Fixed an issue where `CloudFunctionsFunction` runtime was not a supported value.
- Fixed an issue with labels for `BackupDRBackupPlan`.
- Fixed an issue with labels for `RunJob`.
- Fixed a fuzzing issue for `FirestoreField`.
- Fixed an issue with `KMSCryptoKey` import.
- Fixed a flakiness issue in the `MonitoringDashboard` fuzzer.
- Fixed a flakiness issue in tests.
- Fixed an issue with bad labels in tests.
- Fixed an issue with `etag` in direct reconciliation.

**Generative AI on Vertex AI**

**vLLM TPU**

[vLLM TPU](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm-tpu), a
highly-efficient serving framework for large language models (LLM) that's
optimized for [Cloud TPU](https://docs.cloud.google.com/tpu) hardware, is available through
Model Garden.

**Looker Studio**

**Pro feature: Share and schedule reports with Slack**

You can now [send Looker Studio reports to Slack channels and Slack users](https://cloud.google.com/looker/docs/studio/slack) on your Slack workspaces.
This feature is only available to Looker Studio Pro users, and is available in Preview.

**Vertical stacking in responsive reports**

Responsive reports now support vertical stacking. You can add multiple components to a column within a section. [Learn more about creating responsive reports](https://cloud.google.com/looker/docs/studio/create-a-responsive-report).

**Policy Intelligence**

You can use Policy Troubleshooter to
[remediate access issues](https://docs.cloud.google.com/policy-intelligence/docs/remediate-requests). This
feature is available in
[Preview](https://cloud.google.com/products#product-launch-stages).

**Security Command Center**

Security Command Center and [attack path simulations](https://docs.cloud.google.com/security-command-center/docs/attack-exposure-learn)
use Compute Engine and Google Kubernetes Engine operating system and software
vulnerabilities to detect toxic combinations and chokepoints.

## October 15, 2025

**Backup and DR**

Backup and DR Service 11.0.16.253 is now available to update your backup/recovery appliances. Refer to these [instructions](https://cloud.google.com/backup-disaster-recovery/docs/configuration/update-appliance) to update your appliance.

- Guardrails have been defined for each backup/recovery appliance to specify the number of supported job slots, ensuring smooth parallel backup and mount jobs.

Introducing notifications and alerts for the following critical events:

- Processes not running on a backup/recovery appliance
- Expired certificates
- No jobs running on a backup/recovery appliance
- CPU and memory usage exceeding threshold values
- Backup/recovery appliance appliance version out of support
- Backup/recovery appliance updates available

You can subscribe to these events and configure email alerts.

**BigQuery**

You can
[visualize your geospatial query results](https://docs.cloud.google.com/bigquery/docs/geospatial-visualize)
on an interactive map in BigQuery Studio. This feature is
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

You can use the `dbt-bigquery` adapter to run Python code that's defined in
BigQuery DataFrames. For more information, see
[Use BigQuery DataFrames in dbt](https://docs.cloud.google.com/bigquery/docs/dataframes-dbt).
This feature is
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

**Cloud Service Mesh**

**1.25.5-asm.7 is now available for in-cluster Cloud Service Mesh.**

You can now download 1.25.5-asm.7 for in-cluster Cloud Service Mesh. It includes the features of [Istio 1.25.5](https://istio.io/latest/news/releases/1.25.x/announcing-1.25.5/) subject to the list of [supported features](https://cloud.google.com/service-mesh/v1.25/docs/supported-features-in-cluster). Cloud Service Mesh version 1.25.5-asm.7 uses envoy v1.33.10-dev.

For details on upgrading Cloud Service Mesh, see [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/v1.25/docs/upgrade/upgrade).

1.25.5-asm.7 includes the fixes for the following CVEs:

| CVE | Proxy | Control Plane | CNI | Distroless |
| --- | --- | --- | --- | --- |
| [CVE-2025-6297](https://ubuntu.com/security/CVE-2025-6297) | Yes | Yes | Yes | - |
| [CVE-2024-10963](https://ubuntu.com/security/CVE-2024-10963) | Yes | Yes | Yes | - |
| [CVE-2025-4802](https://security-tracker.debian.org/tracker/CVE-2025-4802) | - | - | - | Yes |
| [CVE-2025-8058](https://ubuntu.com/security/CVE-2025-8058) | Yes | Yes | Yes | Yes |

**1.26.4-asm.7 is now available for in-cluster Cloud Service Mesh.**

You can now download 1.26.4-asm.7 for in-cluster Cloud Service Mesh. It includes the features of [Istio 1.26.4](https://istio.io/latest/news/releases/1.26.x/announcing-1.26.4/) subject to the list of [supported features](https://cloud.google.com/service-mesh/docs/supported-features-in-cluster).

For details on upgrading Cloud Service Mesh, see [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/docs/upgrade/upgrade). Cloud Service Mesh version 1.26.4-asm.7 uses Envoy v1.34.8-dev.

1.26.4-asm.7 includes the fixes for the following CVEs:

| CVE | Proxy | Control Plane | CNI | Distroless |
| --- | --- | --- | --- | --- |
| [CVE-2024-10963](https://ubuntu.com/security/CVE-2024-10963) | Yes | Yes | Yes | - |
| [CVE-2025-8058](https://ubuntu.com/security/CVE-2025-8058) | Yes | Yes | Yes | Yes |
| [CVE-2025-4802](https://security-tracker.debian.org/tracker/CVE-2025-4802) | - | - | - | Yes |

**1.27.1-asm.5 is now available for in-cluster Cloud Service Mesh.**

You can now download 1.27.1-asm.5 for in-cluster Cloud Service Mesh. It includes the features of [Istio 1.27.1](https://istio.io/latest/news/releases/1.27.x/announcing-1.27/) subject to the list of [supported features](https://cloud.google.com/service-mesh/docs/supported-features-in-cluster).

For details on upgrading Cloud Service Mesh, see [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/docs/upgrade/upgrade). Cloud Service Mesh version 1.27.1-asm.5 uses Envoy v1.35.4-dev.

1.27.1-asm.5 includes the fixes for the following CVEs:

| CVE | Proxy | Control Plane | CNI | Distroless |
| --- | --- | --- | --- | --- |
| [CVE-2025-6297](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-6297) | Yes | Yes | Yes | - |
| [CVE-2024-10963](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2024-10963) | Yes | Yes | Yes | - |
| [CVE-2025-9230](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-9230) | Yes | Yes | Yes | - |
| [CVE-2025-8058](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-8058) | Yes | Yes | Yes | Yes |
| [CVE-2025-4802](https://security-tracker.debian.org/tracker/CVE-2025-4802) | - | - | - | Yes |

In-cluster Cloud Service Mesh 1.24 is no longer supported. For more information and to view the earliest end-of-life dates for other versions, see [Supported versions](https://cloud.google.com/service-mesh/docs/supported-features-in-cluster#supported_versions).

**Generative AI on Vertex AI**

**Anthropic's Claude Haiku 4.5**

You can use Anthropic's
[Claude Haiku 4.5](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude/haiku-4-5)
in Model Garden.

**Veo video generation**

Veo 3.1 is available in Preview, and introduces the following models:

- [Veo\
3.1 preview](https://cloud.google.com/vertex-ai/generative-ai/docs/models/veo/3-1-generate-preview)
- [Veo 3.1\
Fast preview](https://cloud.google.com/vertex-ai/generative-ai/docs/models/veo/3-1-fast-generate-preview).

For more information, see the following:

- [Generate videos with Veo on Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/overview)
- [Generate Veo videos from text prompts](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-text)
- [Generate Veo videos from an image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-an-image)
- [Generate Veo videos using first and last frames](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-first-and-last-frames)
- [Direct Veo using a reference image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/use-reference-images-to-guide-video-generation)
- [Veo video generation API](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/veo-video-generation)

**Veo video generation**

Veo 2 supports adding and removing objects from videos in Preview.

For more information about Veo 2, see [Veo 2\
Preview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/veo/2-0-generate-preview)

For more information about adding and removing objects, see the following:

- [Insert objects into Veo videos](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/insert-objects-into-videos)
- [Remove objects from Veo videos](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/remove-objects-from-videos)
- [Veo video generation API](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/veo-video-generation)

**Veo video generation**

Veo 2 supports adding and removing objects from videos in Preview.

For more information about Veo 2, see [Veo 2\
Preview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/veo/2-0-generate-preview)

For more information about adding and removing objects, see the following:

- [Insert objects into Veo videos](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/insert-objects-into-videos)
- [Remove objects from Veo videos](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/remove-objects-from-videos)
- [Veo video generation API](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/veo-video-generation)

**Google Cloud Armor**

Cloud Armor's [Hierarchical security policies](https://docs.cloud.google.com/armor/docs/hierarchical-policies-overview) that facilitate centralized control, enhanced consistency, operational efficiency, and effective delegation of security policy management is Generally Available.

**Google Cloud Contact Center as a Service**

**Mobile SDK patch 2.14.1 is released**

This patch adds the `didHandleUjetError` function to the iOS SDK. The `didHandleUjetError` function can listen for and handle the following errors:

- `networkError`
- `authenticationError`
- `authenticationJwtError`
- `voipConnectionError`
- `voipLibraryNotFound`
- `chatLibraryNotFound`

For more information, see [Fallback](https://cloud.google.com/contact-center/ccai-platform/docs/ios-sdk-guide#fallback).

**Google Distributed Cloud (software only) for VMware**

Google Distributed Cloud (software only) for VMware 1.31.1000-gke.44 is
available for
[download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/downloads). To
upgrade, see [Upgrade a\
cluster](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/upgrading).
Distributed Cloud 1.31.1000-gke.44 runs on Kubernetes
v1.31.12-gke.600.

If you are using a third-party storage vendor, check the [GDC Ready storage\
partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document
to make sure the storage vendor has already passed the qualification for this
release.

After a release, it takes approximately 7 to 14 days for the version to become
available for use with [GKE On-Prem API\
clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

The following issues were fixed in 1.31.1000-gke.44:

- Fixed vulnerabilities listed in [Vulnerability fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/vulnerabilities).

**Google Distributed Cloud (software only) for bare metal**

Google Distributed Cloud for bare metal 1.31.1000-gke.44 is now available for
[download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/downloads). To
upgrade, see [Upgrade\
clusters](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade).
Distributed Cloud for bare metal 1.31.1000-gke.44 runs on
Kubernetes v1.31.12-gke.600.

After a release, it takes approximately 7 to 14 days for the version to become
available for installations or upgrades with the [GKE On-Prem API\
clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/installing/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

If you use a third-party storage vendor, check the [Ready storage\
partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document
to make sure the storage vendor has already passed the qualification for this
release of Distributed Cloud for bare metal.

The following issues were fixed in 1.31.1000-gke.44:

- Fixed an issue where the cluster restore process leaves the Kubelet
certificate files as regular files instead of symbolic links, preventing
certificate rotation.

- Fixed the `etcd-cleanup` job timeout issue caused by the use of incorrect
certificates.

- Fixed vulnerabilities listed in [Vulnerability\
fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities).


For information about the latest known issues, see [Google Distributed Cloud\
for bare metal known\
issues](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/troubleshooting/known-issues)
in the Troubleshooting section.

**Google Kubernetes Engine**

#### (2025-R43) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- Version [1.34.1-gke.1293000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.31.13-gke.1040000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.1-gke.1431000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
- The following versions are no longer available in the Rapid channel:
 - 1.31.12-gke.1265000
 - 1.31.13-gke.1008000
 - 1.32.9-gke.1072000
 - 1.32.9-gke.1092000
 - 1.33.5-gke.1080000
 - 1.33.5-gke.1125000
 - 1.34.0-gke.2201000
 - 1.34.1-gke.1127000
 - 1.34.1-gke.1279000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - 1.31 to [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - 1.32 to [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - 1.34 to [1.34.1-gke.1293000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)

### Regular channel

- Version [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Regular channel:
 - 1.31.12-gke.1220000
 - 1.32.9-gke.1010000
 - 1.33.4-gke.1350000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)

### Stable channel

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.31 to [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.32 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.32 to [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.33 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

### Extended channel

- Version [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2740000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2767000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1979000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.2002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1349000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2697000
 - 1.28.15-gke.2751000
 - 1.29.15-gke.1936000
 - 1.29.15-gke.1989000
 - 1.30.14-gke.1336000
 - 1.31.12-gke.1220000
 - 1.32.9-gke.1010000
 - 1.33.4-gke.1350000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.27 to [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.28 to [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - 1.29 to [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)

### No channel

- Version [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335) is now the default version for cluster creation.
- The following versions are now available:
 - [1.31.13-gke.1040000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2767000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.2002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1349000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1040000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1134000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

#### (2025-R43) Security updates

This release includes new GKE versions that use updated
Container-Optimized OS images. These updated images are cumulative,
incorporating security fixes from all Container-Optimized OS
versions released since the previous GKE release.

To identify the specific vulnerabilities that were resolved in each updated
Container-Optimized OS image, see the **Security** release notes
for that image. The following table includes links to the release notes for
each updated Container-Optimized OS image:

| GKE version | Container-Optimized OS version | Details |
| --- | --- | --- |
| 1.34.1-gke.1431000 | cos-beta-125-19216-0-76 | [cos-beta-125-19216-0-76 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m125#cos-beta-125-19216-0-76_) |

#### (2025-R43) Version updates

- Version [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2740000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2767000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1979000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.2002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1349000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2697000
 - 1.28.15-gke.2751000
 - 1.29.15-gke.1936000
 - 1.29.15-gke.1989000
 - 1.30.14-gke.1336000
 - 1.31.12-gke.1220000
 - 1.32.9-gke.1010000
 - 1.33.4-gke.1350000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.27 to [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.28 to [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - 1.29 to [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)

#### (2025-R43) Version updates

- Version [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335) is now the default version for cluster creation.
- The following versions are now available:
 - [1.31.13-gke.1040000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2767000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.2002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1349000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1040000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1134000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

#### (2025-R43) Version updates

- Version [1.34.1-gke.1293000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.31.13-gke.1040000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.1-gke.1431000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
- The following versions are no longer available in the Rapid channel:
 - 1.31.12-gke.1265000
 - 1.31.13-gke.1008000
 - 1.32.9-gke.1072000
 - 1.32.9-gke.1092000
 - 1.33.5-gke.1080000
 - 1.33.5-gke.1125000
 - 1.34.0-gke.2201000
 - 1.34.1-gke.1127000
 - 1.34.1-gke.1279000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - 1.31 to [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - 1.32 to [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - 1.34 to [1.34.1-gke.1293000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)

#### (2025-R43) Version updates

- Version [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Regular channel:
 - 1.31.12-gke.1220000
 - 1.32.9-gke.1010000
 - 1.33.4-gke.1350000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)

#### (2025-R43) Version updates

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.31 to [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.32 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.32 to [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.33 to [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

**Google SecOps**

The Netskope v1 API feed has been deprecated by Netskope. If you are using the Netskope REST API v1 with Google SecOps, you must switch to the Netskope REST API v2.

**Google SecOps Marketplace**

**CrowdStrike Falcon**: Version 66.0

- The following new action has been added:

 - **Get Alert Details**

**Azure Active Directory**: Version 19.0

- Improved performance by implementing a direct API filter query for group name
searches, which avoids fetching all groups and significantly reduces execution
time in large-group environments, in the following action:

 - **List Members in Group**

**CrowdStrike Falcon**: Version 66.0

- Updated entity processing logic in the following actions:

 - **Contain Endpoint**

 - **Download File**

 - **Execute Command**

 - **Get Host Information**

 - **Lift Contained Endpoint**

 - **List Host Vulnerabilities**

 - **On-Demand Scan**

 - **Run Script**

Updated dependencies in the following integrations:

- **Microsoft Teams**: Version 30.0

- **Microsoft Graph Mail Delegated**: Version 8.0

- **Exchange**: Version 114.0

- **Case Federation**: Version 5.0

- **Azure Security Center**: Version 12.0


**Microsoft Teams**: Version 30.0

- **Integration**: Fixed an issue with the special characters in the query
parameters.

**Okta**: Version 10.0

- Updated the pagination processing mechanism in the following actions:

 - **List Users**

 - **Add Group**

 - **Get Group**

 - **List Providers**

**ThreatQ**: Version 15.0

- Updated the API request payload to align with a change in the ThreatQ API in
the following actions:

 - **Enrich IP**

 - **Enrich URL**

 - **Enrich Email**

 - **Enrich Hash**

 - **Enrich CVE**

**UrlScan.io**: Version 26.0

- Added ability to scan domains and IPs in the following action:

 - **URL Check**

**Google SecOps SIEM**

**CrowdStrike Falcon**: Version 66.0

- The following new action has been added:

 - **Get Alert Details**

**Azure Active Directory**: Version 19.0

- Improved performance by implementing a direct API filter query for group name
searches, which avoids fetching all groups and significantly reduces execution
time in large-group environments, in the following action:

 - **List Members in Group**

**CrowdStrike Falcon**: Version 66.0

- Updated entity processing logic in the following actions:

 - **Contain Endpoint**

 - **Download File**

 - **Execute Command**

 - **Get Host Information**

 - **Lift Contained Endpoint**

 - **List Host Vulnerabilities**

 - **On-Demand Scan**

 - **Run Script**

Updated dependencies in the following integrations:

- **Microsoft Teams**: Version 30.0

- **Microsoft Graph Mail Delegated**: Version 8.0

- **Exchange**: Version 114.0

- **Case Federation**: Version 5.0

- **Azure Security Center**: Version 12.0


**Microsoft Teams**: Version 30.0

- **Integration**: Fixed an issue with the special characters in the query
parameters.

**Okta**: Version 10.0

- Updated the pagination processing mechanism in the following actions:

 - **List Users**

 - **Add Group**

 - **Get Group**

 - **List Providers**

**ThreatQ**: Version 15.0

- Updated the API request payload to align with a change in the ThreatQ API in
the following actions:

 - **Enrich IP**

 - **Enrich URL**

 - **Enrich Email**

 - **Enrich Hash**

 - **Enrich CVE**

**UrlScan.io**: Version 26.0

- Added ability to scan domains and IPs in the following action:

 - **URL Check**

The Netskope v1 API feed has been deprecated by Netskope. If you are using the Netskope REST API v1 with Google SecOps, you must switch to the Netskope REST API v2.

The Netskope v1 API feed has been deprecated by Netskope. If you are using the Netskope REST API v1 with Google SecOps, you must switch to the Netskope REST API v2.

**Google SecOps SOAR**

**CrowdStrike Falcon**: Version 66.0

- The following new action has been added:

 - **Get Alert Details**

**Azure Active Directory**: Version 19.0

- Improved performance by implementing a direct API filter query for group name
searches, which avoids fetching all groups and significantly reduces execution
time in large-group environments, in the following action:

 - **List Members in Group**

**CrowdStrike Falcon**: Version 66.0

- Updated entity processing logic in the following actions:

 - **Contain Endpoint**

 - **Download File**

 - **Execute Command**

 - **Get Host Information**

 - **Lift Contained Endpoint**

 - **List Host Vulnerabilities**

 - **On-Demand Scan**

 - **Run Script**

Updated dependencies in the following integrations:

- **Microsoft Teams**: Version 30.0

- **Microsoft Graph Mail Delegated**: Version 8.0

- **Exchange**: Version 114.0

- **Case Federation**: Version 5.0

- **Azure Security Center**: Version 12.0


**Microsoft Teams**: Version 30.0

- **Integration**: Fixed an issue with the special characters in the query
parameters.

**Okta**: Version 10.0

- Updated the pagination processing mechanism in the following actions:

 - **List Users**

 - **Add Group**

 - **Get Group**

 - **List Providers**

**ThreatQ**: Version 15.0

- Updated the API request payload to align with a change in the ThreatQ API in
the following actions:

 - **Enrich IP**

 - **Enrich URL**

 - **Enrich Email**

 - **Enrich Hash**

 - **Enrich CVE**

**UrlScan.io**: Version 26.0

- Added ability to scan domains and IPs in the following action:

 - **URL Check**

**Virtual Private Cloud**

Private Service Connect health is available in **Preview**.

Private Service Connect health lets service producers define health states to support automatic cross-region failover for consumers that use Private Service Connect backends. For more information, see [About Private Service Connect health for automatic cross-region failover](https://cloud.google.com/vpc/docs/about-private-service-connect-health).

## October 14, 2025

**Apigee API hub**

**New MCP API style system attribute**

The system-defined API style attribute now includes a new value: **MCP**. This lets you classify and govern APIs based on the latest Model Context Protocol (MCP) standards.

For more information, see [System attributes](https://cloud.google.com/apigee/docs/apihub/manage-attributes#system-attributes).

**Apigee APIM Operator**

**Removal of deprecated Gemini Code Assist `@Apigee` tool.**

The Gemini Code Assist `@Apigee` tool is shut down as of October 14, 2025.

See [Gemini Code Assist @Apigee tool deprecation](https://docs.cloud.google.com/apigee/docs/deprecations/apigee-tool) for information.

**Apigee X**

**Removal of deprecated Gemini Code Assist `@Apigee` tool.**

The Gemini Code Assist `@Apigee` tool is shut down as of October 14, 2025.

See [Gemini Code Assist @Apigee tool deprecation](https://docs.cloud.google.com/apigee/docs/deprecations/apigee-tool) for information.

**Backup and DR**

You can now set up backup vault specific workload quotas for critical resources like data sources, backups, backup plans, and backup plan associations. Until now these quotas were set up only at the project level, not at the workload level.

**BigQuery**

You can now use [SQL cells](https://docs.cloud.google.com/bigquery/docs/create-notebooks#cells) to write,
edit, and run SQL queries on your BigQuery data directly from your
notebooks. This feature is in
[Preview](https://cloud.google.com/products#product-launch-stages).

The BigQuery Data Transfer API (bigquerydatatransfer.googleapis.com) is now
enabled by default for every new Google Cloud project. This feature is
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

You can now [embed natural language as comments in existing SQL to refine and\
transform your code](https://docs.cloud.google.com/bigquery/docs/write-sql-gemini#generate_sql_from_a_comment).
This feature is [preview](https://cloud.google.com/products#product-launch-stages).

**Colab Enterprise**

**SQL cells**

[Preview](https://cloud.google.com/products#product-launch-stages): You can
use SQL cells to write, edit, and run SQL queries directly from your
Colab Enterprise notebooks. For more information, see
[Use SQL cells](https://docs.cloud.google.com/colab/docs/sql-cells).

**Generative AI on Vertex AI**

**Imagen 4 preview models**

The following Imagen 4 preview models will be removed on
November 30, 2025 :
`imagen-4.0-generate-preview-06-06`,
`imagen-4.0-ultra-generate-preview-06-06`, and
`imagen-4.0-fast-generate-preview-06-06`. To avoid service
disruption, migrate all workflows that use Imagen 4 preview models before
November 30, 2025 , 2025, to the following Imagen 4 Generally
Available models: `imagen-4.0-generate-001`,
`imagen-4.0-ultra-generate-001`,
`imagen-4.0-fast-generate-001`.

**Google Cloud Contact Center as a Service**

**Portal version 3.40 pre-release notes**

Here are the pre-release notes for portal version 3.40. When we release version 3.40, we expect the new capabilities to be as shown here.

**New variables for custom lookup URLs**

We've added the following five variables for custom lookup URLs:

- **CUSTOMER\_PHONE\_NUMBER**: the end-user's phone number
- **SUPPORT\_PHONE\_NUMBER**: your call center's phone number that an end-user calls in on
- **OUTBOUND\_NUMBER**: the phone number an agent uses when making an outbound call
- **SESSION\_ID**: the session ID
- **CUSTOM\_AGENT\_ID**: an optional agent ID

**Agent desktop maintains state after refresh**

While you're using the agent desktop, if you refresh your browser, the agent desktop now maintains its state. This means that active conversations, finished tabs, and recently closed sessions remain as they were before the refresh.

**Search in email channel by email address and name**

Agents can now search for email sessions by email address and name in the email adapter.

User experience change: The search pane in the email adapter includes two new fields: **Email Address** and **Name**.

**Customize the color of the Start Screen Share button**

You can now control the color of the **Start Screen Share** button to match the color palette of your brand.

**The europe-west4 and europe-west6 regions are available for Agent Assist conversation profiles**

The `europe-west4` and `europe-west6` regions are now available when you create an Agent Assist conversation profile for a Dialogflow CX virtual agent. For more information, see [Create conversation profile for Dialogflow CX virtual agents](https://cloud.google.com/contact-center/ccai-platform/docs/create-a-dialogflow-agent#create-cp).

**Web SDK: Support for hiding the download transcript option**

You can now configure the web SDK to do the following on the end-user's chat screen:

- Hide the **Download transcript** menu option during a chat session

- Hide the **Download transcript** button after a chat session ends


**Web SDK: Support for hiding the Start a new conversation button**

You can now configure the web SDK to hide the **Start a new conversation** button on the end-user's chat screen after the session ends.

The following issues were addressed in this release:

- Fixed an issue that prevented administrators from configuring virtual agents on the top level for IVR queues.

- Fixed an issue where attempting to configure automatic redirection settings for the top level of an IVR queue returned an error.

- Fixed in issue that caused incorrect agent monitoring and reporting data when a virtual agent escalated a call to a queue in a different language.

- Fixed issue for HubSpot users where the call adapter got stuck on a non-functional reconnect page after a session expired.

- Fixed an issue for HubSpot users where the **Delay call record creation until the call is connected to agent** checkbox didn't appear in the **CRM Record Creation Details** pane.

- Fixed an issue that prevented agents from ending direct SMS chat sessions.

- Fixed an issue for Microsoft Windows 11 users that prevented agents from entering Japanese characters in the chat screen during chat sessions and into the notes during wrap-up.

- Fixed an issue where SDK custom data that was passed using the web SDK didn't appear in the agent adapter.

- Fixed an issue that prevented custom links entered in the chat adapter from being converted into clickable links.

- Fixed an issue in the chat screen of the chat adapter where the **Missed target response time** message was partially obscured by the formatting toolbar.

- Fixed an issue where agents couldn't initiate a callback to a missed agent-to-agent call from the **History** tab of the agent adapter.

- Fixed an issue where predictive outbound calling campaigns stalled and incorrectly moved contacts to the **Redialed** list before retrying them. This prevented the campaigns from completing successfully.

- Fixed an issue in the **Call Details** pane where the **Recording Message Sequence** settings were incorrectly inactive when the **Play Call Recording Messages** checkboxes were cleared.

Administrators: In the **Call Details** pane, we changed **Recording Message Sequence** to **Recording Message Sequence for Outbound Calls** for clarity.

- Fixed an issue where the customized greeting for an automatic redirection rule didn't play for calls that entered the queue using a Direct Access Phone (DAP) number.

- Fixed an issue that occurred when a call was made from the global contact list. On the **Details** tab of the call adapter, the destination name didn't display. Instead, the destination phone number displayed.

- Fixed an agent desktop issue where an agent status that was configured with a role restriction mistakenly appeared in the status list for a user assigned to that restricted role.

- Fixed an issue where searching for an inbound-only queue on the **Phone Number Management** page failed to return a result.

- Fixed an issue that caused queue duration and wait duration to be reported as `0`. This occurred when the **Call Service Level Target** on a queue settings page was set to a number that exceeded the maximum allowed limit.

- Fixed an issue where a team assigned to a preference profile added only 1 user to the profile's users count, instead of adding the total number of users on the team.

- Fixed an issue where agents were timed out for inactivity while composing an email in the email adapter.

- Fixed an issue where users with a custom role were unable to save changes in the **Chat Settings** pane, even when their role had **View** and **Edit** permissions.

- Fixed an issue that occurred after an agent configured their own hours of operation settings in the agent adapter. Those settings didn't appear for administrators in the agent's user profile on the **Settings > Users & Team > Manage Users & Teams** page. This prevented the administrator from making other edits to the agent's profile without overwriting the agent's hours of operation settings.

- Fixed an issue where CRM tickets weren't created for some calls.

- Fixed an issue where outbound SIP calls incorrectly appended data parameters, causing calls to fail.

- Fixed a Web SDK security vulnerability associated with DOMPurify.

- Fixed an issue where chat metadata wasn't saved to external storage. This occurred when an end-user ended a chat after escalating from a virtual agent but before being connected to a human agent.


**Google Kubernetes Engine**

In GKE versions 1.32.4-gke.1029000 and later, MountVolume calls
for network file system (NFS) volumes might fail with the following error:
`mount.nfs:rpc.statd is not running but is required for remote locking`.

This failure can occur if a Pod mounting an NFS volume runs on the same node as
an NFS server Pod, and the NFS server Pod starts before the client Pod attempts
to mount the volume. This scenario causes a conflict over the `rpcbind` service,
which prevents the service from starting correctly on the node for the client
Pod, leading to the mount failure.

As a workaround, deploy [this\
DaemonSet](https://github.com/GoogleCloudPlatform/kubernetes-engine-samples/blob/main/troubleshooting/nfs-mount-workaround/daemonset.yaml)
on all nodes where you mount the NFS volumes. The DaemonSet ensures that
the required services start correctly.

**Organization Policy**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Datastream resources. For more information, see [Manage Application Integration resources using custom constraints](https://cloud.google.com/datastream/docs/custom-constraints). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Resource Manager**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Datastream resources. For more information, see [Manage Application Integration resources using custom constraints](https://cloud.google.com/datastream/docs/custom-constraints). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

## October 13, 2025

**Bigtable**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-bigtable](https://github.com/googleapis/java-bigtable)

#### [2.67.1](https://github.com/googleapis/java-bigtable/compare/v2.67.0...v2.67.1) (2025-10-08)

##### Dependencies

- Update shared dependencies ( [#2686](https://github.com/googleapis/java-bigtable/issues/2686)) ( [d7eaa02](https://github.com/googleapis/java-bigtable/commit/d7eaa02d89a63d9f9197d26e430267eff200b126))

### Python

### Changes for [google-cloud-bigtable](https://github.com/googleapis/python-bigtable)

#### [2.33.0](https://github.com/googleapis/python-bigtable/compare/v2.32.0...v2.33.0) (2025-10-06)

##### Features

- Add support for Proto and Enum types ( [#1202](https://github.com/googleapis/python-bigtable/issues/1202)) ( [34ceb86](https://github.com/googleapis/python-bigtable/commit/34ceb86007db08d453fa25cca4968d5b498ffcd6))
- Expose universe\_domain for tpc ( [#1150](https://github.com/googleapis/python-bigtable/issues/1150)) ( [451fd97](https://github.com/googleapis/python-bigtable/commit/451fd97e435218ffed47d39423680ffc4feccac4))

##### Bug Fixes

- Fix instance registration cleanup on early iterator termination ( [#1216](https://github.com/googleapis/python-bigtable/issues/1216)) ( [bbfd746](https://github.com/googleapis/python-bigtable/commit/bbfd746c61a6362efa42c7899ec3e34ceb541c83))
- Refactor channel refresh ( [#1174](https://github.com/googleapis/python-bigtable/issues/1174)) ( [6fa3008](https://github.com/googleapis/python-bigtable/commit/6fa30084058bc34d4487d1fee5c87d7795ff167a))

**Cloud Storage**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Node.js

### Changes for [@google-cloud/storage](https://github.com/googleapis/nodejs-storage)

#### [7.17.2](https://github.com/googleapis/nodejs-storage/compare/v7.17.1...v7.17.2) (2025-10-06)

##### Bug Fixes

- Common Service: should retry a request failed ( [#2652](https://github.com/googleapis/nodejs-storage/issues/2652)) ( [b38b5d2](https://github.com/googleapis/nodejs-storage/commit/b38b5d221f2cb72658c1eb4a726315ab395a542c))
- Implement path containment to prevent traversal attacks ( [#2654](https://github.com/googleapis/nodejs-storage/issues/2654)) ( [08d7abf](https://github.com/googleapis/nodejs-storage/commit/08d7abf32dd365b24ce34c66174be06c30bfce8f))

### Java

### Changes for [google-cloud-storage](https://github.com/googleapis/java-storage)

#### [2.58.1](https://github.com/googleapis/java-storage/compare/v2.58.0...v2.58.1) (2025-10-06)

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.3 ( [ba84793](https://github.com/googleapis/java-storage/commit/ba847937e553f6a47aa459f634f63ed42310762d))
- Update BlobReadSession ScatteringByteChannel projection to use less CPU ( [#3324](https://github.com/googleapis/java-storage/issues/3324)) ( [678fecc](https://github.com/googleapis/java-storage/commit/678feccc972e557380e9ba5fcd52be099440197d))
- Update DefaultRetryContext to trap and forward RejectedExceptionException to onFailure ( [#3327](https://github.com/googleapis/java-storage/issues/3327)) ( [1be31bd](https://github.com/googleapis/java-storage/commit/1be31bdfbc0283733e86b049d3be1911db50fb96))
- Update PCU request building logic to properly clear crc32c and md5 ( [#3323](https://github.com/googleapis/java-storage/issues/3323)) ( [4da9f31](https://github.com/googleapis/java-storage/commit/4da9f3108d27f5c2ed3cc39eec161651f421e4db))

##### Dependencies

- Update dependency com.google.apis:google-api-services-storage to v1-rev20250925-2.0.0 ( [#3313](https://github.com/googleapis/java-storage/issues/3313)) ( [ab310eb](https://github.com/googleapis/java-storage/commit/ab310eb5af51ed332329abd6c3441d18f9965571))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.3 ( [#3325](https://github.com/googleapis/java-storage/issues/3325)) ( [4d3e3be](https://github.com/googleapis/java-storage/commit/4d3e3be27811ad92becc93321048c4268cec2fcf))
- Update googleapis/sdk-platform-java action to v2.62.3 ( [#3322](https://github.com/googleapis/java-storage/issues/3322)) ( [a5808ea](https://github.com/googleapis/java-storage/commit/a5808ea168a81f07040276c1a05da67108fda37f))

### Python

### Changes for [google-cloud-storage](https://github.com/googleapis/python-storage)

#### [3.4.1](https://github.com/googleapis/python-storage/compare/v3.4.0...v3.4.1) (2025-10-08)

##### Bug Fixes

- Fixes [#1561](https://github.com/googleapis/python-storage/issues/1561) by adding an option to specify the entire object checksum for resumable uploads via the `upload_from_string`, `upload_from_file`, and `upload_from_filename` methods ( [acb918e](https://github.com/googleapis/python-storage/commit/acb918e20f7092e13d72fc63fe4ae2560bfecd40))

**Container Optimized OS**

### cos-dev-129-19319-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.50](https://cos.googlesource.com/third_party/kernel/+/3c1532a68eb1ef3c5e11dc5b860713612086c4ce) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19319.0.0/lakitu/gpu_driver_versions.textproto) |

Updated the Linux kernel to v6.12.50.

Added support for NVIDIA driver v580.95.05. Updated all latest driver version and default driver versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.95.05.

Upgraded app-containers/docker-credential-helpers to v0.9.4.

Updated toolbox container image tag to v20251002.

Upgraded chromeos-base/google-breakpad to v2025.10.06.205107-r254.

Upgraded dev-libs/expat to v2.7.3.

Upgraded sys-apps/hwdata to v0.399.

Upgraded net-libs/libtirpc to v1.3.7.

Partially fixed an issue where excessive contention among writeback kworkers when switching a large number of inodes between cgroups could lead to system unresponsiveness.

Upgraded open-vm-tools to 13.0.5. This fixes CVE-2025-41244 in anthos variant.

Fixed CVE-2025-11081, CVE-2025-11082 and CVE-2025-11083 in sys-libs/binutils-libs.

Updated dev-python/urllib3 to v2.5.0. This resolves
CVE-2025-50181.

Updated sys-apps/coreutils to v9.5. This resolves
CVE-2024-0684.

Fixed KCTF-134121b in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811493 -> 811438
- Changed: net.ipv4.udp\_mem: 188034 250714 376068 -> 188034 250715 376068

### cos-121-18867-199-98

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/45bce2b8e465ad477610e2c5d7562a63161c2e93) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.98/lakitu/gpu_driver_versions.textproto) |

Added support for NVIDIA driver v580.95.05. Updated all latest driver version and default driver versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.95.05.

Upgraded app-admin/node-problem-detector to v0.8.22.

Updated toolbox container image tag to v20251002.

Upgraded sys-apps/hwdata to v0.399.

Partially fixed an issue where excessive contention among writeback kworkers when switching a large number of inodes between cgroups could lead to system unresponsiveness.

Fixed CVE-2025-41244 in app-emulation/open-vm-tools in
anthos variant.

Fixed CVE-2025-11081, CVE-2025-11082 and CVE-2025-11083 in sys-libs/binutils-libs.

Fixed CVE-2025-23143 in the Linux kernel.

Fixed CVE-2025-39947 in the Linux kernel.

Fixed KCTF-134121b in the Linux kernel.

Fixed CVE-2025-39931 in the Linux kernel.

Fixed CVE-2025-39953 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811724 -> 811792

### cos-125-19216-0-87

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.46](https://cos.googlesource.com/third_party/kernel/+/5ee1685d45ceceb19bdc81e90ae4e54c24ab561a) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.87/lakitu/gpu_driver_versions.textproto) |

Added support for NVIDIA driver v580.95.05. Updated all latest driver version and default driver versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.95.05.

Upgraded app-admin/node-problem-detector to v0.8.22.

Upgraded sys-apps/hwdata to v0.399.

Partially fixed an issue where excessive contention among writeback kworkers when switching a large number of inodes between cgroups could lead to system unresponsiveness.

Fixed CVE-2025-11081, CVE-2025-11082 and CVE-2025-11083 in sys-libs/binutils-libs.

Fixed CVE-2025-39931 in the Linux kernel.

Fixed CVE-2025-39953 in the Linux kernel.

Fixed CVE-2025-39947 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811500 -> 811514

### cos-113-18244-448-73

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.151](https://cos.googlesource.com/third_party/kernel/+/5d50d9defad33f7338599079ca039107113994b5) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.73/lakitu/gpu_driver_versions.textproto) |

Updated toolbox container image tag to v20251002.

Upgraded sys-apps/hwdata to v0.399.

Fixed CVE-2025-11081, CVE-2025-11082 and CVE-2025-11083 in sys-libs/binutils-libs.

Fixed CVE-2025-23143 in the Linux kernel.

Fixed KCTF-134121b in the Linux kernel.

Fixed CVE-2025-39931 in the Linux kernel.

Fixed CVE-2025-39953 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811950 -> 812035

### cos-117-18613-339-97

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/66eb292ddbb8ce45011021bc66763a342024033e) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.97/lakitu/gpu_driver_versions.textproto) |

Added support for NVIDIA driver v580.95.05. Updated all latest driver version and default driver versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.95.05.

Upgraded app-admin/node-problem-detector to v0.8.22.

Fixed CVE-2025-11081, CVE-2025-11082 and CVE-2025-11083 in sys-libs/binutils-libs.

Fixed CVE-2025-23143 in the Linux kernel.

Fixed CVE-2025-39947 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811755 -> 811830

**Dataproc**

**Serverless for Apache Spark:** Runtimes rollout with Apache Spark upgrade to version [3.5.3](https://spark.apache.org/releases/spark-release-3-5-3.html) in the latest [1.2](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/spark-runtime-versions#spark_runtime_version_12) and [2.2](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/spark-runtime-versions#spark_runtime_version_22) Serverless for Apache Spark runtime versions has started and is expected to finish by October 16th.

**Managed Lustre**

Google Cloud Managed Lustre now fully supports data transfers to and from Cloud Storage buckets that have Object Lifecycle Management (OLM) or Autoclass enabled.

**Policy Intelligence**

Due to an ongoing issue, IAM recommender role recommendations
might be out of date and inaccurate. Removing roles or permissions can break
existing processes. Therefore, please validate usage before applying any changes.

**Pub/Sub**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-pubsub](https://github.com/googleapis/java-pubsub)

#### [1.142.0](https://github.com/googleapis/java-pubsub/compare/v1.141.5...v1.142.0) (2025-10-07)

##### Features

- Support the protocol version in StreamingPullRequest ( [af40810](https://github.com/googleapis/java-pubsub/commit/af40810ea0668ce4e8c4d69bdbb4b281073976d0))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.3 ( [af40810](https://github.com/googleapis/java-pubsub/commit/af40810ea0668ce4e8c4d69bdbb4b281073976d0))

##### Dependencies

- Update actions/checkout action to v5 ( [#2562](https://github.com/googleapis/java-pubsub/issues/2562)) ( [b7fa499](https://github.com/googleapis/java-pubsub/commit/b7fa49968e85dfeba8a84ea29f8ddf9d33ef22c5))
- Update actions/checkout action to v5 ( [#2573](https://github.com/googleapis/java-pubsub/issues/2573)) ( [4153dba](https://github.com/googleapis/java-pubsub/commit/4153dbacb386b130780c8d1e5596e3502af8e32b))
- Update dependency com.google.cloud:google-cloud-bigquery to v2.55.1 ( [#2566](https://github.com/googleapis/java-pubsub/issues/2566)) ( [66c9ec4](https://github.com/googleapis/java-pubsub/commit/66c9ec4a26b76ca384dce71a8ab6bce8cd34b8a3))
- Update dependency com.google.cloud:google-cloud-core to v2.60.2 ( [#2557](https://github.com/googleapis/java-pubsub/issues/2557)) ( [460bcd9](https://github.com/googleapis/java-pubsub/commit/460bcd9158e7058f710f43200b7b7737eb47839c))
- Update dependency com.google.cloud:google-cloud-core to v2.60.3 ( [#2571](https://github.com/googleapis/java-pubsub/issues/2571)) ( [ac2c85a](https://github.com/googleapis/java-pubsub/commit/ac2c85ad62525aee236af54f6b5c9b1eacf4d22a))
- Update dependency com.google.cloud:google-cloud-storage to v2.58.0 ( [#2561](https://github.com/googleapis/java-pubsub/issues/2561)) ( [0189388](https://github.com/googleapis/java-pubsub/commit/0189388edb4d618d65f33718922ca1b11f71cb15))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.3 ( [#2572](https://github.com/googleapis/java-pubsub/issues/2572)) ( [0785ee4](https://github.com/googleapis/java-pubsub/commit/0785ee490e858c104c420046e0098d81154ae273))
- Update dependency org.assertj:assertj-core to v3.27.6 ( [#2560](https://github.com/googleapis/java-pubsub/issues/2560)) ( [c82766a](https://github.com/googleapis/java-pubsub/commit/c82766a9efb2bb4df01fb7fdcb35259db39e05c7))

**Secret Manager**

For more information, see [Synchronize secrets to Kubernetes Secrets](https://cloud.google.com/secret-manager/docs/sync-k8-secrets).

## October 12, 2025

**Apigee hybrid**

### hybrid v1.15.1

On October 10, 2025 we released an updated version of the Apigee hybrid software, 1.15.1.

- For information on upgrading, see [Upgrading Apigee hybrid to version 1.15](https://cloud.google.com/apigee/docs/hybrid/v1.15/upgrade).
- For information on new installations, see [The big picture](https://cloud.google.com/apigee/docs/hybrid/v1.15/big-picture).

**Recurring, top-up, and setup fees for Apigee hybrid monetization**

Apigee hybrid now supports recurring, top-up, and setup fees for monetization. For information see [Enabling monetization for Apigee hybrid](https://cloud.google.com/apigee/docs/hybrid/v1.15/monetization-for-hybrid).

**Apigee policies for LLM/GenAI workloads**

Apigee hybrid now supports the following Apigee policies with support for LLM/GenAI workloads.

- [SemanticCacheLookup policy](https://cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-lookup-policy)
- [SemanticCachePopulate policy](https://cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-populate-policy)
- [SanitizeUserPrompt](https://cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy)
- [SanitizeModelResponse](https://cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy)

The Apigee semantic caching policies enable intelligent response reuse based on semantic similarity. Using these policies in your Apigee API proxies can minimize redundant backend API calls, reduce latency, and lower operational costs. With this release, the semantic caching policies support URL templating, enabling the use of variables for AI model endpoint values.

The Model Armor policies protect your AI applications by sanitizing user prompts to and responses from large language models (LLMs). Using these policies in your Apigee API proxies can mitigate the risks associated with LLM usage by leveraging Model Armor to detect prompt injection, prevent jailbreak attacks, apply responsible AI filters, filter malicious URLs, and protect sensitive data.

For more information on using these policies in your Apigee API proxies, see:

- [Get started with semantic caching policies](https://cloud.google.com/apigee/docs/api-platform/tutorials/using-semantic-caching-policies)
- [Get started with Apigee Model Armor policies](https://cloud.google.com/apigee/docs/api-platform/tutorials/using-model-armor-policies)

| Bug ID | Description |
| --- | --- |
| **451375397** | **The `apigee-pull-push.sh` script could return a No such image error message.** |
| **445912919** | **Unused files and folders have been removed from the Apigee hybrid Helm charts to prevent potential security exposure and streamline the product installation and upgrade process.** |
| **442501403** | **Fixed an issue that caused incorrect target latency metrics in Apigee Analytics when a `TargetEndpoint` is configured with a ` `.** |
| **437999897** | **Reduced the log level for failed geo IP lookups to address excessive log messages for private IP addresses.** |
| **431930277**, **395272878** | **When the configuration property [`envs.managementCallsSkipProxy`](https://cloud.google.com/apigee/docs/hybrid/v1.15/config-prop-ref#envs-managementcallsskipproxy) is set to `true` via helm for environment-level forward proxy, trace and analytics (which use `googleapis.com`) will skip forward proxy.** |
| **423597917** | **Post of an [`AppGroupAppKey`](https://cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.appgroups.apps.keys/updateAppGroupAppKey) scopes should result in insert operation instead of update.** |
| **420675540** | **Fixed Cassandra based replication for runtime contracts in synchronizer.** |
| **419578402** | **Mint-Mart forward proxy compatible.** |
| **416634326** | **Presence of istio.io Custom Resource Definitions (CRDs) in an Apigee hybrid cluster could cause failure in apigee-ingressgateway-manager pods.** |
| **412740465** | **Fixed issue where zipkin headers were not generated by Apigee Ingress Gateway.** |
| **409048431** | **Fixes a vulnerability which could allow a SAML signature verification to be bypassed.** |
| **378686709** | **The use of wildcards (\*) in Apigee proxy basepaths would conflict with other explicit basepaths, resulting in a 404 error.** To apply this fix, follow the procedure in [Known issue 378686709](https://cloud.google.com/apigee/docs/release/known-issues#378686709). |
| **367815792** | **Two new Flow Variables: `app_group_app` and `app_group_name` have been added to VerifyApiKey and Access Token policy.** |

| Bug ID | Description |
| --- | --- |
| **448498138** | **Security fixes for `apigee-runtime`.** This addresses the following vulnerability: - [CVE-2024-40094](https://nvd.nist.gov/vuln/detail/CVE-2024-40094) |
| **447367372** | **Security fixes for `apigee-runtime`.** This addresses the following vulnerability: - [CVE-2025-58057](https://nvd.nist.gov/vuln/detail/CVE-2025-58057) |
| **418557195** | **Security fixes for `apigee-fluent-bit`.** This addresses the following vulnerabilities: - [CVE-2025-24528](https://nvd.nist.gov/vuln/detail/CVE-2025-24528) - [CVE-2025-4207](https://nvd.nist.gov/vuln/detail/CVE-2025-4207) - [CVE-2025-1390](https://nvd.nist.gov/vuln/detail/CVE-2025-1390) - [CVE-2024-26462](https://nvd.nist.gov/vuln/detail/CVE-2024-26462) - [CVE-2024-13176](https://nvd.nist.gov/vuln/detail/CVE-2024-13176) |
| **N/A** | **Security fixes for `apigee-fluent-bit`.** This addresses the following vulnerabilities: - [CVE-2025-32990](https://nvd.nist.gov/vuln/detail/CVE-2025-32990) - [CVE-2025-32988](https://nvd.nist.gov/vuln/detail/CVE-2025-32988) |
| **N/A** | **Security fixes for `apigee-hybrid-cassandra`.** This addresses the following vulnerability: - [CVE-2025-23015](https://nvd.nist.gov/vuln/detail/CVE-2025-23015) |
| **N/A** | **Security fixes for `apigee-mart-server`.** This addresses the following vulnerabilities: - [CVE-2025-58057](https://nvd.nist.gov/vuln/detail/CVE-2025-58057) - [CVE-2025-58056](https://nvd.nist.gov/vuln/detail/CVE-2025-58056) - [CVE-2025-55163](https://nvd.nist.gov/vuln/detail/CVE-2025-55163) - [CVE-2025-48924](https://nvd.nist.gov/vuln/detail/CVE-2025-48924) - [CVE-2025-48795](https://nvd.nist.gov/vuln/detail/CVE-2025-48795) - [CVE-2025-48734](https://nvd.nist.gov/vuln/detail/CVE-2025-48734) - [CVE-2025-24970](https://nvd.nist.gov/vuln/detail/CVE-2025-24970) - [CVE-2024-47554](https://nvd.nist.gov/vuln/detail/CVE-2024-47554) - [CVE-2024-47535](https://nvd.nist.gov/vuln/detail/CVE-2024-47535) - [CVE-2024-13009](https://nvd.nist.gov/vuln/detail/CVE-2024-13009) - [CVE-2024-8184](https://nvd.nist.gov/vuln/detail/CVE-2024-8184) - [CVE-2024-7254](https://nvd.nist.gov/vuln/detail/CVE-2024-7254) - [CVE-2024-6763](https://nvd.nist.gov/vuln/detail/CVE-2024-6763) |
| **N/A** | **Security fixes for `apigee-stackdriver-logging-agent`.** This addresses the following vulnerabilities: - [CVE-2025-58767](https://nvd.nist.gov/vuln/detail/CVE-2025-58767) - [CVE-2025-24294](https://nvd.nist.gov/vuln/detail/CVE-2025-24294) - [CVE-2023-33953](https://nvd.nist.gov/vuln/detail/CVE-2023-33953) - [CVE-2022-32511](https://nvd.nist.gov/vuln/detail/CVE-2022-32511) - [CVE-2022-29181](https://nvd.nist.gov/vuln/detail/CVE-2022-29181) - [CVE-2022-24839](https://nvd.nist.gov/vuln/detail/CVE-2022-24839) - [CVE-2022-24836](https://nvd.nist.gov/vuln/detail/CVE-2022-24836) - [CVE-2022-0759](https://nvd.nist.gov/vuln/detail/CVE-2022-0759) - [CVE-2021-41817](https://nvd.nist.gov/vuln/detail/CVE-2021-41817) - [CVE-2021-31799](https://nvd.nist.gov/vuln/detail/CVE-2021-31799) - [CVE-2021-30560](https://nvd.nist.gov/vuln/detail/CVE-2021-30560) - [CVE-2021-28965](https://nvd.nist.gov/vuln/detail/CVE-2021-28965) - [CVE-2021-23214](https://nvd.nist.gov/vuln/detail/CVE-2021-23214) - [CVE-2020-25695](https://nvd.nist.gov/vuln/detail/CVE-2020-25695) - [CVE-2020-25694](https://nvd.nist.gov/vuln/detail/CVE-2020-25694) - [CVE-2020-25613](https://nvd.nist.gov/vuln/detail/CVE-2020-25613) - [CVE-2019-3881](https://nvd.nist.gov/vuln/detail/CVE-2019-3881) - [CVE-2018-25032](https://nvd.nist.gov/vuln/detail/CVE-2018-25032) - [CVE-2018-1115](https://nvd.nist.gov/vuln/detail/CVE-2018-1115) - [CVE-2018-10915](https://nvd.nist.gov/vuln/detail/CVE-2018-10915) - [CVE-2018-1058](https://nvd.nist.gov/vuln/detail/CVE-2018-1058) - [CVE-2018-1053](https://nvd.nist.gov/vuln/detail/CVE-2018-1053) - [CVE-2017-7546](https://nvd.nist.gov/vuln/detail/CVE-2017-7546) - [CVE-2017-7484](https://nvd.nist.gov/vuln/detail/CVE-2017-7484) - [CVE-2017-15098](https://nvd.nist.gov/vuln/detail/CVE-2017-15098) - [CVE-2017-14798](https://nvd.nist.gov/vuln/detail/CVE-2017-14798) - [CVE-2016-7954](https://nvd.nist.gov/vuln/detail/CVE-2016-7954) - [CVE-2016-7048](https://nvd.nist.gov/vuln/detail/CVE-2016-7048) - [CVE-2016-5424](https://nvd.nist.gov/vuln/detail/CVE-2016-5424) - [CVE-2016-5423](https://nvd.nist.gov/vuln/detail/CVE-2016-5423) - [CVE-2016-0766](https://nvd.nist.gov/vuln/detail/CVE-2016-0766) - [CVE-2015-3167](https://nvd.nist.gov/vuln/detail/CVE-2015-3167) - [CVE-2015-3166](https://nvd.nist.gov/vuln/detail/CVE-2015-3166) - [CVE-2015-0244](https://nvd.nist.gov/vuln/detail/CVE-2015-0244) - [CVE-2015-0243](https://nvd.nist.gov/vuln/detail/CVE-2015-0243) - [CVE-2015-0241](https://nvd.nist.gov/vuln/detail/CVE-2015-0241) |

**Documentation change**

The following documents have been changed or introduced to align the Apigee hybrid installation guides with the supported methods for service account authentication:

- [Service account authentication methods in Apigee hybrid](https://cloud.google.com/apigee/docs/hybrid/v1.15/sa-authentication-methods) \- A new overview topic for service account authentication.
- [Storing service account keys in Kubernetes secrets](https://cloud.google.com/apigee/docs/hybrid/v1.15/storing-sa-keys-in-k8s-secrets) \- A new topic.
- [Step 4: Create service accounts](https://cloud.google.com/apigee/docs/hybrid/v1.15/install-service-accounts) \- Rewritten to accommodate all supported methods of service account authentication.
- [Step 5: Set up service account authentication](https://cloud.google.com/apigee/docs/hybrid/v1.15/install-sa-authentication) \- A new topic on configuring authentication after creating service accounts.
- [Step 7: Create the overrides](https://cloud.google.com/apigee/docs/hybrid/v1.15/install-create-overrides) and [Step 11: Install Apigee hybrid Using Helm](https://cloud.google.com/apigee/docs/hybrid/v1.15/install-helm-charts) \- Topics revised to provide templates, examples, and procedures for each supported type of service account authentication.
- **Step 11(Optional): Configure Workload Identity** \- Topic removed. The procedures are included in [Step 11: Install Apigee hybrid Using Helm: WIF for GKE](https://cloud.google.com/apigee/docs/hybrid/v1.15/install-helm-charts.html#wif-for-gke)

## October 10, 2025

**Application Integration**

**Manage Application Integration resources using custom constraints**

You can now use custom constraints with Organization Policy to provide more granular control over specific fields for some Application Integration resources. For more information, see [Manage Application Integration resources using custom constraints](https://cloud.google.com/application-integration/docs/custom-constraints). This feature is now available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud Composer**

A new Cloud Composer release has started on **October 10, 2025**. Get ready
for upcoming changes and features as we roll out the new release to all regions.
This release is in progress at the moment. Listed changes and features might
not be available in some regions yet.

_(Cloud Composer 2 versions from 2.12.0 to 2.12.3)_ Fixed a problem where
Airflow components in the environment's cluster were running out of ephemeral
storage. This change rolls out gradually over several releases to all regions
supported by Cloud Composer 2.

New [Airflow builds](https://cloud.google.com/composer/docs/composer-versions#images-composer-3)
are available in Cloud Composer 3:

- [composer-3-airflow-2.10.5-build.16](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-10-5-build-16) (default)
- [composer-3-airflow-2.9.3-build.36](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-9-3-build-36)

New [images](https://cloud.google.com/composer/docs/composer-versions#images-composer-2)
are available in Cloud Composer 2:

- [composer-2.14.4-airflow-2.10.5](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-4-airflow-2-10-5) (default)
- [composer-2.14.4-airflow-2.9.3](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-4-airflow-2-9-3)

The following Cloud Composer versions and builds have reached their
[end of support period](https://cloud.google.com/composer/docs/composer-versioning-overview#version-deprecation-and-support):
composer-2.9.6-\*, composer-3-airflow-2.7.3-build.17,
composer-3-airflow-2.7.3-build.18, composer-3-airflow-2.9.1-build.8, and
composer-3-airflow-2.9.1-build.9.

**Cluster Toolkit**

Cluster Toolkit release version v1.68.0 is available. This release
introduces the option to download the NVIDIA Collective Communications Library
(NCCL) software packages `libnccl2` and `libnccl-dev` for A3U and A4H machine
types, as well as other minor changes. For more information about this release,
see the [Release Announcement on\
GitHub](https://github.com/GoogleCloudPlatform/cluster-toolkit/discussions/4756).

This release supports the generally available, open-source IBM Spectrum Symphony
HostFactory connectors for Google Compute Engine and Google Kubernetes Engine
(GKE), which can be deployed through Cluster Toolkit to extend your on-premises
cluster or run entirely within Google Cloud. For more information, see [Run IBM\
Spectrum Symphony\
workloads](https://cloud.google.com/cluster-toolkit/docs/ibm-symphony/ibm-symphony).

**Database Center**

You can monitor the inventory, metrics, and alerts for Oracle Database@Google Cloud
databases using Database Center. For more information, see
[Metrics and alerting policy filters](https://cloud.google.com/database-center/docs/metrics).
Oracle Database@Google Cloud support in Database Center is in
[Preview](https://cloud.google.com/products/#product-launch-stages).
During Preview, you can't monitor health issues for Oracle Database@Google Cloud
databases.

**Looker**

**Conversational Analytics in Looker**

The following features are available in [Preview](https://cloud.google.com/products#product-launch-stages) for use with [Conversational Analytics in Looker](https://cloud.google.com/looker/docs/studio/conversational-analytics-looker) instances that are running Looker 25.18.9 or later:

- New model-specific Looker permissions are available to manage and use the [Conversational Analytics data agents](https://cloud.google.com/looker/docs/studio/conversational-data-agents-looker#before-you-begin) that are created to chat with Looker Explores. You can grant these permissions to users as part of a [custom role](https://cloud.google.com/looker/docs/admin-panel-users-roles#create-custom-roles), or use one of two new [default roles](https://cloud.google.com/looker/docs/admin-panel-users-roles#default_roles), **Conversational Analytics Agent Manager** and **Conversational Analytics User**, to manage and use agents, respectively.
- You can now select up to five Looker Explores as data sources for a data agent in Looker.
- You can now [share data agents](https://cloud.google.com/looker/docs/studio/conversational-data-agents-looker#share-data-agents) to let other users chat with your agent and its Explores.

(This release note was updated on October 10, 2025 to correct the Looker version for this release.)

**Media CDN**

Media CDN supports multipart range requests, which enable users to request
multiple non-contiguous segments of a file in a single HTTP request.
This feature is in **Preview**.

For more information, see [Multipart range requests](https://docs.cloud.google.com/media-cdn/docs/caching#multipart-range-requests).

**Organization Policy**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Application Integration resources. For more information, see [Manage Application Integration resources using custom constraints](https://cloud.google.com/application-integration/docs/custom-constraints). This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Resource Manager**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Application Integration resources. For more information, see [Manage Application Integration resources using custom constraints](https://cloud.google.com/application-integration/docs/custom-constraints). This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Security Command Center**

[Correlated Threats](https://docs.cloud.google.com/security-command-center/docs/correlated-threats-overview) is available
in [Preview](https://cloud.google.com/products#product-launch-stages). This
feature combines related threat findings together by using the security graph,
helping you to prioritize and respond to active threats.

**Sensitive Data Protection**

The `BRAZIL_RG_NUMBER` infoType detector is available in all regions. For more information about all built-in infoTypes, see the [InfoType detector reference](https://cloud.google.com/dlp/docs/infotypes-reference).

## October 09, 2025

**Agent Assist**

Agent assist offers [AI coach](https://cloud.google.com/agent-assist/docs/ai-coach-overview) in GA. AI coach automatically suggests responses to an agent during a customer service conversation. AI coach is available in all Google Cloud [languages](https://cloud.google.com/agent-assist/docs/languages) and [regions](https://cloud.google.com/agent-assist/docs/regionalization).

[OpenAPI and Integration Connectors tools](https://cloud.google.com/agent-assist/docs/tools) are generally available in Agent Assist. Google Cloud enables the use of this external API and data source to improve Agent Assist integrations.

Agent Assist offers the following functions in addition to [generative knowledge assist](https://cloud.google.com/agent-assist/docs/generative-knowledge-assist) features:

- Apply [document and safety filters](https://cloud.google.com/agent-assist/docs/ka-filters).
- [Configure Pub/Sub notifications](https://cloud.google.com/agent-assist/docs/pubsub-notifications) for empty suggestions.
- [Troubleshoot knowledge assist features](https://cloud.google.com/agent-assist/docs/troubleshoot-ka).

**Anthos Config Management**

Addressed multiple Common Vulnerabilities and Exposures (CVEs) by updating dependencies.

**Apigee APIM Operator**

**Deprecation of the Gemini Code Assist `@Apigee` tool.**

The Gemini Code Assist `@Apigee` tool is deprecated and will be shut down as of October 14, 2025.

See [Gemini Code Assist @Apigee tool deprecation](https://docs.cloud.google.com/apigee/docs/deprecations/apigee-tool) for information.

**Apigee X**

**Deprecation of the Gemini Code Assist `@Apigee` tool.**

The Gemini Code Assist `@Apigee` tool is deprecated and will be shut down as of October 14, 2025.

See [Gemini Code Assist @Apigee tool deprecation](https://docs.cloud.google.com/apigee/docs/deprecations/apigee-tool) for information.

**BigQuery**

An updated version of the [ODBC driver for BigQuery](https://docs.cloud.google.com/bigquery/docs/reference/odbc-jdbc-drivers#odbc_release_3151022) is now available.

You can [allocate idle slots fairly](https://docs.cloud.google.com/bigquery/docs/slots#fairness) across
reservations within a single admin project. This ensures each reservation
receives an approximately equal share of available capacity. This feature is now
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

You can set a [maximum slot\
limit](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#predictable) for a
reservation. You can configure the maximum reservation size when creating or
updating a reservation. This feature is now [generally\
available](https://cloud.google.com/products#product-launch-stages) (GA).

[Security, privacy, and compliance for Gemini in\
BigQuery](https://docs.cloud.google.com/gemini/docs/bigquery/security-privacy-compliance) details how
customer data is protected and processed by Gemini in BigQuery.

**Cloud Build**

The Service Account User role has been removed from the Cloud Build Permissions page in the Google Cloud Console. Instead, when you enable certain roles on your Cloud Build service account, you can configure your Cloud Build Service account to impersonate the service account of the managed services related to those roles. This configuration lets you deploy builds using managed services while maintaining minimal permissions. For more information, see [Configure Cloud Build service account impersonation for managed services](https://cloud.google.com/build/docs/deploying-builds/cb-sa-imp).

In addition, the Cloud Build Permissions page in the Google Cloud Console will only show the [legacy Cloud Build service account](https://cloud.google.com/build/docs/cloud-build-service-account#about_legacy) if your organization's policy allows it.

**Cloud Composer**

[Upgrade checks](https://cloud.google.com/composer/docs/composer-3/upgrade-environments#upgrade-check)
are now generally available (GA) in Cloud Composer 3 and Cloud Composer 2.

**Cloud Logging**

The query builder in the Log Analytics page is
[generally available](https://docs.cloud.google.com/products#product-launch-stages) (GA). For more
information, see [Build, edit, and run a query](https://docs.cloud.google.com/logging/docs/analyze/query-and-view#query-builder).

**Container Optimized OS**

### cos-117-18613-339-89

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/2ffcc1008ec07bc0d54abf1e34ffa84d16b697cb) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.89/lakitu/gpu_driver_versions.textproto) |

Updated toolbox container image tag to v20251002.

Upgraded sys-apps/hwdata to v0.399.

Partially fixed the system not responding caused by excessive contention among writeback kworkers when switching a large number of inodes between cgroups.

Fixed KCTF-134121b in the Linux kernel.

Fixed CVE-2025-39953 in the Linux kernel.

Fixed CVE-2025-39931 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811788 -> 811755

### cos-125-19216-0-80

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.46](https://cos.googlesource.com/third_party/kernel/+/499c3487fad22aa2a6160db596030afb3de49edd) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.80/lakitu/gpu_driver_versions.textproto) |

Promoted Milestone 125 to stable.

Fixed KCTF-134121b in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811450 -> 811500
- Changed: net.ipv4.udp\_mem: 188034 250715 376068 -> 188034 250714 376068

Updated toolbox container image tag to v20251002.

**Generative AI on Vertex AI**

**Imagen**

Imagen's virtual try-on model, `virtual-try-on-preview-08-04`
was updated on September 30, 2025, to more accurately preserve the person's
body shape and preserve the garment's identity.

**Google Cloud Contact Center as a Service**

**Version 3.39 is released**

All release notes published on this date are part of version 3.39.

The timing of the update to your instance depends on the deployment schedule that you have chosen. For more information, see [Deployment schedules](https://cloud.google.com/contact-center/ccai-platform/docs/deployment-schedules).

**Destination queue name and session history is available in the agent adapter**

The agent adapter now displays the destination queue during transfers and deflections for IVR calls. The agent adapter also displays transfer history in the **Call details** and **Chat details** tabs.

User experience changes:

- The **Call details** and **Chat details** tabs in the agent adapter have a new **Transfer History** section.
- The chat pane in the chat adapter has a new **Transfers** button that opens the **Transfer History** pane.

Administrators: There's a new checkbox at **Settings > Operation Management > Transfer history** for turning on transfer history in the agent adapter.

For more information, see [Transfer history and queue information in the agent adapter](https://cloud.google.com/contact-center/ccai-platform/docs/queue-info-transfer-history-agent-adapter).

**Improved controls over the ordering of key-value pairs in the agent adapter and CRM records**

Google Cloud CCaaS has improved controls over the ordering of the key-value pairs that appear in the agent adapter and in CRM records. Here's how the ordering controls work:

- **Virtual agents**: When you configure session variables, you can use the new `display_order_in_adapter` property to specify the order that the session variables appear in the agent adapter and in CRM records. For more information, see [Capture from intent response](https://cloud.google.com/contact-center/ccai-platform/docs/va-custom-payload#capture_from_intent_response).

- **Web SDK**: Web SDK custom data is displayed in the agent adapter and CRM records in the order that the key-value pairs appear in the JSON custom data file. For more information about JSON custom data files, see [Chat unsigned custom data](https://cloud.google.com/contact-center/ccai-platform/docs/web-sdk#chat-unsigned-custom-data).


**Virtual agents for the SMS channel**

Virtual agents are now available for the SMS channel. This lets you create virtual agents and assign them to SMS queues, offering virtual agent support to end-users in SMS chat sessions. For more information, see [Virtual agents for SMS](https://cloud.google.com/contact-center/ccai-platform/docs/virtual-agents-for-sms).

**Search in the email channel**

Agents can now search for emails in the agent adapter by keyword, session ID, or subject. For more information, see [Search for emails](https://cloud.google.com/contact-center/ccai-platform/docs/email-adapter#search-for-emails).

**Cancel scheduled calls with the callback calls API**

You can now use the callback calls API to cancel a single scheduled callback call or a list of calls. For more information, see [Callback call API](https://cloud.google.com/contact-center/ccai-platform/docs/callback-call-api).

**Mid-session authentication is supported by all CRM types**

Mid-session authentication is supported by all CRM types, not just custom CRMs. For more information, see [Mid-Session authentication by API](https://cloud.google.com/contact-center/ccai-platform/docs/mid-session-authentication-apps-api).

**New advanced reporting dashboards**

The following new advanced reporting dashboard is available:

- **Deflections**. Get deflection information by queue and for your entire contact center. For more information, see [Deflections dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-deflections).

- **Agent activity timeline**. See the historical activity for an agent. For more information, see [Agent activity timeline dashboard](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-agent-activity-timeline).


**Advanced reporting dashboard updates**

We've made the following updates to the advanced reporting dashboards:

- **Queue Group Dashboards All dashboard**: The tiles and tables on this dashboard have been replaced with the following tables:


 - **Queue Group Performance Calls**: displays detailed performance information for calls by queue group.

 - **Queue Group Performance Chats**: displays detailed performance information for chats by queue group.


For more information, see [Queue Group Dashboards All](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-queue-group-perf#queue-group-dashboards-all).

- **Queue interval dashboards**: The **Queue Interval - Calls** and **Queue Interval - Chats** dashboards have a new **Total Queue Entries** column in the table tile. This is the sum of all inbound interactions that have entered a queue, excluding transfers.

For more information, see [Queue interval dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-queue-interval).

- **Virtual agent dashboards**: On both the **Virtual Agent Dashboard Calls** and **Virtual Agent Dashboard Chats** dashboards, the virtual agent metrics table contains a new **Interaction Outcome** column.

For more information, see [Virtual agent dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-virtual-agent).

- **All Interactions - Chat dashboard**: In the **All Chat Interactions (Historical)** table, if you configure chat transcript storage for your CRM, the values in the **Chat ID** column become links to the chat transcripts.

For more information, see [All interactions dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-all-interactions).

- **New metrics in the Call Queue Metrics (Historical) Explore**: We've added the following two metrics to the **Call Queue Metrics (Historical)** Explore:


 - **CSL %**: Custom Service Level. This is calculated as follows: The number of queued interactions within SLA / The number of queued interactions answered.

 - **Total Queued Answered**: The number of queued interactions answered by a human agent.


For information about metrics in an Explore, see [Create a new metrics tile in a dashboard](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-add-tiles-to-dashboard#create_a_new_metrics_tile_in_a_dashboard).

- **Additional dashboards with advanced capabilities**: the following dashboards now appear on the **Advanced Reporting Landing Page**. This means you can use them to create new custom dashboards or create Looks to link to custom dashboards.

**Performance**


 - **Dispositions / Calls**

 - **Dispositions / Chats**

 - **Deflections / Calls**

 - **Deflections / Chats**

 - **CSAT / Calls**

 - **CSAT / Chats**

 - **Co-browse / Calls**

 - **Co-browse / Chats**

 - **Failed / Calls**

 - **Failed / Chats**

 - **Missed / Calls**

 - **Missed / Chats**


**Agent Reporting**

 - **Agent Activity Timeline**

**Monitoring Dashboards**

 - **Calls Connected**

 - **Chats Connected**

 - **Calls Queued**

 - **Chats Queued**


For more information, see [Advanced capabilities](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-advanced-capabilities).

The following issues were addressed in this release:

- Fixed an issue where incoming chats took precedence over the in-progress chat.

**User experience change**: When a new chat appears in the agent adapter, it no longer takes focus away from the in-progress chat. The in-progress retains focus.

- Fixed a web SDK issue where sensitive data sent by an end-user was redacted for both the end-user and the agent, instead of just for the agent.

- Fixed an issue where the contact list in the agent adapter wouldn't load the full list of contacts.

- Fixed an issue where an agent clicking an email in the agent adapter returned an **Email Not Found** error.

- Fixed an issue where managers assigned to multiple teams were unable to view agent statistics for every team they were assigned to.

- Fixed an issue for ServiceNow users where `call_duration` was using the earliest `connected_at` time instead of the latest `connected_at` time, causing call durations to appear longer than they actually were.

- Fixed an issue in the **Settings > Developer Settings > External Storage** pane where language checkboxes were associated with the **Co-browse Recordings** checkbox instead of the **Session Data Feed** checkbox.

**Administrators**: In the **Settings > Developer Settings > External Storage** pane, the languages checkboxes have moved from the **Co-browse Recordings** checkbox to the **Session Data Feed** checkbox.

- Fixed an issue where agent-initiated outbound calls were using the default number for the selected queue instead of the number chosen by the agent.

- Fixed an issue where the downloaded session chat data report contained an extra quotation mark.

- Fixed an issue where users received an email telling them to create a password after Single Sign-On (SSO) was turned on.

- Fixed an issue where SSO configuration settings in the user's instance were deleted after they turned off SSO.

- Fixed an issue where an administrator couldn't configure agent status restrictions without exposing them to agents.

- Fixed an issue where custom contact lists could only be replaced, and not removed, after they were assigned to a team.

- Fixed an issue where the inheritance indicator and **Reset to parent** button was missing from the queue level **Contact List Management** pane.

- Fixed an issue where the SMS and Web chat availability preferences in the agent adapter were the reverse of how they were configured.

- Fixed an issue where queue transfer restrictions were not saved after being configured.

- Fixed an issue that occurred when a user attempted to name a new queue. The name field abruptly lost focus after the first character, forcing the user to enter the queue name again.

- Fixed an issue where creating an instance would time out and fail.

- Fixed an issue that prevented reports from being downloaded.

- Fixed an issue where the chat history for blended SMS sessions failed to save.

- Fixed an issue where the **Transfer failed** message didn't appear. This occurred when an agent failed to pick up a transferred call before the transferred call expiration time expired.

- Fixed an issue where IVR call recordings failed to save or were corrupted. This resulted in recordings that were only one second long, were saved in the wrong format, or weren't saved at all.

- Fixed an issue where completed chat sessions appeared in the chats waiting area of agent desktop.

- Fixed an issue for CRM users with voicemails that are attached directly to tickets. An incorrect "External Storage must be configured" warning appeared when configuring voicemail options for IVR queues.

- Fixed an issue where transfer restrictions that were configured and saved for a web queue did not appear correctly the next time the **Transfer Restrictions** pane for that queue was viewed.

- Fixed an issue where the unread message count in the chat pane was inconsistent when viewing it from multiple browser tabs.

- Fixed an issue in virtual assistant reporting where the `finish_reason` property was incorrectly assigned to the `undefined` value. Now the `finish_reason` property is assigned to descriptive values that describe the reason for the conclusion of the chat session.

- Fixed an issue where PDF transcripts of chat sessions contained malformed links.

- Fixed an issue in historical reports where the fields in the **Failed Reason Description** column were blank.

- Fixed an issue where CSAT scores were missing from some advanced reporting dashboards.

- Fixed an issue for HubSpot users that caused long delays in case creation for inbound calls.

- Fixed an issue where the photo and video files that the agent provided in pre-session Smart Actions didn't appear in the CRM.

- Fixed an issue where agents in `Unavailable` status couldn't see waiting web chats.

- Fixed an issue where HTML was not rendering properly in virtual agent messages in the agent adapter

- Fixed an issue where agents were not switching into `Wrap-up Exceeded` status after a breakthrough call.

- Fixed an agent desktop issue where administrators were unable to assign announcements to some teams or agents.

- Fixed an agent desktop issue where agents couldn't copy text to the clipboard from an agent desktop custom panel.

- Fixed an agent desktop issue where the term "Anonymous User" wasn't being translated into French.

- Fixed an issue where the `UJET_ID` and `ANI` variables weren't passed correctly for SIP calls.

- Fixed an issue where the chat adapter froze when agents switched between chats.

- Fixed an issue on the **Agents** page of the Google Cloud CCaaS portal where administrators couldn't switch between session types.

- Fixed an issue where a newly added Agent Assist platform displayed as `Invalid` even though it was valid.

- Fixed an issue for Salesforce users where the call button didn't work when an agent attempted to call a number that was attached to a record for a previous call.

- Fixed an issue where audio files with accented characters in their file names failed to play back when using a storage proxy.

- Fixed an agent desktop issue where the `UJET_ID` variable in the custom URL for a custom panel wasn't being passed correctly.

- Fixed an issue where calls originating from a native campaign generated two CRM tickets for the same interaction.

- Fixed latency issues with web SDK Telnyx calls.

- Fixed an issue where outbound Bring Your Own Carrier (BYOC) calls used a number other than the one agents selected in the agent adapter.

- Fixed a Telnyx chatbot worker failure issue where background jobs related to call processing and chatbot escalations were failing and consuming excessive system resources.

- Fixed an issue where calls to the bulk user upload endpoint returned a success status even when the uploads failed.

- Fixed an issue in the chat waiting field of the agent desktop when multiple chats were in wrap-up. Instead of displaying **Wrap-up in progress** for all sessions in wrap-up, some sessions displayed **Auto answered**.

- Fixed an issue in the queue group dashboard where the **Callbacks waiting** tile incorrectly included callbacks that were completed, abandoned, or failed.

- Fixed an issue that caused inbound calls to disconnect if they were routed to an agent with a disabled microphone.

- Fixed an issue for HubSpot users where logging the "call started" event ( `create_activity`) in the ticket was delayed.

- Fixed an issue that prevented transferred calls from being routed to available agents.

- Fixed an issue in the agent adapter for French (Canada) where words weren't translated or were translated incorrectly.

- Fixed an issue in call queue reporting where the Failed Reason Description for voice-scheduled mobile calls was not appearing.

- Fixed an issue that prevented external chat transcripts from being passed into new chat sessions.

- Fixed an advanced reporting issue where CSAT ratings were not appearing correctly when creating custom dashboards.

- Fixed an advanced reporting issue where callbacks waiting metrics didn't match in the following dashboards: **Queue Groups Dashboard Calls** and **Queued Calls Status Dashboard**.


**Google Kubernetes Engine**

For AI models deployed on a GKE cluster, you can view details
about these deployments in the Google Cloud console. The pages include deployment
details, logs, and [observability\
dashboards](https://cloud.google.com/kubernetes-engine/docs/how-to/configure-automatic-application-monitoring#aiml-dashboard).

The following networking features are available:

- In GKE version 1.33.4-gke.1055000 or later, you can control
how external traffic reaches your Services on GKE clusters by
using Network Service Tiers. You can configure the network tier to use either
Standard Tier or Premium Tier when you create or update clusters or when you
update LoadBalancer Services. For more information, see [Configure external\
traffic with Network Service Tiers](https://cloud.google.com/kubernetes-engine/docs/how-to/network-tiers).

- Starting with GKE versions 1.33 and later, you can enable
automatic IP address management (auto IPAM) on GKE clusters. Auto
IPAM dynamically adds or removes additional IP address ranges for nodes and Pods
as the cluster scales up or down. This feature eliminates the need for large,
potentially wasteful, upfront IP reservations and manual intervention during
cluster scaling. For more information, see [Use auto IP address\
management](https://cloud.google.com/kubernetes-engine/docs/how-to/enable-auto-ipam).

- In GKE version 1.30.3-gke.1211000 and later, you can assign
additional subnets to a VPC-native cluster. Additional subnets
assigned to a cluster let you create new node pools where IPv4 addresses for
both nodes and Pods come from the additional subnet ranges. This enhancement
removes single-subnet limitations, increases scalability, and enhances the
flexibility of your GKE clusters. For more information, see [Add subnets to\
clusters](https://cloud.google.com/kubernetes-engine/docs/how-to/multi-subnet-cluster).


**Google SecOps**

**Customize Events table columns in Search**

You can now specify which columns appear in the **Events** table on the
**Search** page and in tables within your dashboard widgets. Use the `select`
and `unselect` keywords to define the displayed columns.

For more information, see [Control columns using select and unselect keywords](https://docs.cloud.google.com/chronicle/docs/investigation/select-unselect).

**Google SecOps Marketplace**

**Google Threat Intelligence**: Version 5.0

- Added ability to filter by issue name in the following connector:

 - **Google Threat Intelligence - ASM Issues Connector**
- Added ability to filter events in the following connector:

 - **Google Threat Intelligence - DTM Alerts Connector**

**Microsoft Teams**: Version 29.0

- Refactored action logic in the following actions:

 - **Get Authorization**

 - **Generate Token**

**Google Workspace**: Version 22.0

- Updated the action description to reflect that the action deletes the
extension from the blocklist rather than deleting the extension from the
organizational unit in the following action:

 - **Delete Extension**

**Google Chronicle**: Version 66.0

- Updated processing of reference list rows in the following action:

 - **Get Reference Lists**

**Google SecOps SIEM**

**Google Threat Intelligence**: Version 5.0

- Added ability to filter by issue name in the following connector:

 - **Google Threat Intelligence - ASM Issues Connector**
- Added ability to filter events in the following connector:

 - **Google Threat Intelligence - DTM Alerts Connector**

**Microsoft Teams**: Version 29.0

- Refactored action logic in the following actions:

 - **Get Authorization**

 - **Generate Token**

**Google Workspace**: Version 22.0

- Updated the action description to reflect that the action deletes the
extension from the blocklist rather than deleting the extension from the
organizational unit in the following action:

 - **Delete Extension**

**Google Chronicle**: Version 66.0

- Updated processing of reference list rows in the following action:

 - **Get Reference Lists**

**Customize Events table columns in Search**

You can now specify which columns appear in the **Events** table on the
**Search** page and in tables within your dashboard widgets. Use the `select`
and `unselect` keywords to define the displayed columns.

For more information, see [Control columns using select and unselect keywords](https://docs.cloud.google.com/chronicle/docs/investigation/select-unselect).

**Customize Events table columns in Search**

You can now specify which columns appear in the **Events** table on the
**Search** page and in tables within your dashboard widgets. Use the `select`
and `unselect` keywords to define the displayed columns.

For more information, see [Control columns using select and unselect keywords](https://docs.cloud.google.com/chronicle/docs/investigation/select-unselect).

**Google SecOps SOAR**

**Google Threat Intelligence**: Version 5.0

- Added ability to filter by issue name in the following connector:

 - **Google Threat Intelligence - ASM Issues Connector**
- Added ability to filter events in the following connector:

 - **Google Threat Intelligence - DTM Alerts Connector**

**Microsoft Teams**: Version 29.0

- Refactored action logic in the following actions:

 - **Get Authorization**

 - **Generate Token**

**Google Workspace**: Version 22.0

- Updated the action description to reflect that the action deletes the
extension from the blocklist rather than deleting the extension from the
organizational unit in the following action:

 - **Delete Extension**

**Google Chronicle**: Version 66.0

- Updated processing of reference list rows in the following action:

 - **Get Reference Lists**

**Vertex AI Workbench**

**M134 release**

The M134 release of Vertex AI Workbench instances includes the following:

- Patched a regression with custom notebook metrics reporting (for example,
`jupyterlab_kernels` and `docker_status metrics`).
- Updated the Dataproc JupyterLab plugin ( `dataproc-jupyter-plugin`) to
version 0.1.92.
- When using Google Cloud CLI commands, the `project` and `region` properties
are preset.

## October 08, 2025

**Access Approval**

NCC Gateway is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Access Transparency**

NCC Gateway is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**BigQuery**

The [default limit of `QueryUsagePerDay`](https://docs.cloud.google.com/bigquery/quotas#query_jobs) for
on-demand pricing has changed. The default limit of all new projects is now 200
TiB. For existing projects, the default limit has been set based on your
project's usage over the last 30 days. Projects that have [custom cost\
controls](https://docs.cloud.google.com/bigquery/docs/custom-quotas) configured or that use
[reservations](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management) aren't affected.
If the new limit might affect your workload, create a [custom cost\
control](https://docs.cloud.google.com/bigquery/docs/custom-quotas) based on your workload needs.

You can set [labels](https://docs.cloud.google.com/bigquery/docs/labels-intro) on reservations. These labels
can be used to organize your reservations and for billing analysis. This feature
is [generally\
available](https://cloud.google.com/products#product-launch-stages) (GA).

You can [specify which reservation a query uses at\
runtime](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#flexible), and [set IAM\
policies directly on\
reservations](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#securable). This
provides more flexibility and fine-grained control over resource management.
This feature is [generally\
available](https://cloud.google.com/products#product-launch-stages) (GA).

**Google Cloud Architecture Center**

(New guide) [Choose a design pattern for your agentic AI system](https://cloud.google.com/architecture/choose-design-pattern-agentic-ai-system): Learn how to select an agent design pattern to build your agentic AI system.

**Google Kubernetes Engine**

#### (2025-R42) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- The following versions are now available in the Rapid channel:
 - [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.1-gke.1279000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
 - [1.34.1-gke.1293000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1267000
 - 1.30.14-gke.1316000
 - 1.30.14-gke.1325000
 - 1.31.12-gke.1220000
 - 1.32.9-gke.1010000
 - 1.33.4-gke.1350000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)

### Regular channel

- Version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1150000
 - 1.30.14-gke.1267000
 - 1.31.11-gke.1036000
 - 1.32.8-gke.1170000
 - 1.33.4-gke.1245000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

### Stable channel

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1108000
 - 1.30.14-gke.1130000
 - 1.32.8-gke.1108000
 - 1.33.4-gke.1134000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.31 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.32 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.33 to [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

### Extended channel

- Version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2751000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1989000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1336000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2630000
 - 1.28.15-gke.2740000
 - 1.29.15-gke.1851000
 - 1.29.15-gke.1979000
 - 1.31.11-gke.1036000
 - 1.32.8-gke.1170000
 - 1.33.4-gke.1245000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.27 to [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.28 to [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - 1.29 to [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - 1.31 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

### No channel

- Version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2751000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1989000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1336000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.30.14-gke.1108000
 - 1.30.14-gke.1130000
 - 1.30.14-gke.1150000
 - 1.30.14-gke.1267000
 - 1.30.14-gke.1316000
 - 1.30.14-gke.1325000
 - 1.32.6-gke.1060000
 - 1.32.8-gke.1108000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.33 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

#### (2025-R42) Security updates

This release includes new GKE versions that use updated
Container-Optimized OS images. These updated images are cumulative,
incorporating security fixes from all Container-Optimized OS
versions released since the previous GKE release.

To identify the specific vulnerabilities that were resolved in each updated
Container-Optimized OS image, see the **Security** release notes
for that image. The following table includes links to the release notes for
each updated Container-Optimized OS image:

| GKE version | Container-Optimized OS version | Details |
| --- | --- | --- |
| 1.33.5-gke.1162000 | cos-121-18867-199-80 | [cos-121-18867-199-80 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m121#cos-121-18867-199-80_) |
| 1.34.1-gke.1279000 | cos-121-18867-199-80 | [cos-121-18867-199-80 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m121#cos-121-18867-199-80_) |
| 1.28.15-gke.2751000 | cos-113-18244-448-58 | [cos-113-18244-448-58 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m113#cos-113-18244-448-58_) |
| 1.29.15-gke.1989000 | cos-113-18244-448-58 | [cos-113-18244-448-58 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m113#cos-113-18244-448-58_) |
| 1.30.14-gke.1336000 | cos-113-18244-448-58 | [cos-113-18244-448-58 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m113#cos-113-18244-448-58_) |
| 1.31.13-gke.1023000 | cos-117-18613-339-77 | [cos-117-18613-339-77 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m117#cos-117-18613-339-77_) |
| 1.32.9-gke.1108000 | cos-117-18613-339-77 | [cos-117-18613-339-77 release notes](https://docs.cloud.google.com/container-optimized-os/docs/release-notes/m117#cos-117-18613-339-77_) |

#### (2025-R42) Version updates

- Version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2751000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1989000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1336000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2630000
 - 1.28.15-gke.2740000
 - 1.29.15-gke.1851000
 - 1.29.15-gke.1979000
 - 1.31.11-gke.1036000
 - 1.32.8-gke.1170000
 - 1.33.4-gke.1245000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.27 to [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.28 to [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - 1.29 to [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - 1.31 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

#### (2025-R42) Version updates

- Version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2751000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1989000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1336000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.30.14-gke.1108000
 - 1.30.14-gke.1130000
 - 1.30.14-gke.1150000
 - 1.30.14-gke.1267000
 - 1.30.14-gke.1316000
 - 1.30.14-gke.1325000
 - 1.32.6-gke.1060000
 - 1.32.8-gke.1108000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.33 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

#### (2025-R42) Version updates

- The following versions are now available in the Rapid channel:
 - [1.31.13-gke.1023000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1162000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.1-gke.1279000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
 - [1.34.1-gke.1293000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1267000
 - 1.30.14-gke.1316000
 - 1.30.14-gke.1325000
 - 1.31.12-gke.1220000
 - 1.32.9-gke.1010000
 - 1.33.4-gke.1350000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)

#### (2025-R42) Version updates

- Version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1150000
 - 1.30.14-gke.1267000
 - 1.31.11-gke.1036000
 - 1.32.8-gke.1170000
 - 1.33.4-gke.1245000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.30 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.31 to [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.32 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.31 to [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - 1.32 to [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - 1.33 to [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

#### (2025-R42) Version updates

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1108000
 - 1.30.14-gke.1130000
 - 1.32.8-gke.1108000
 - 1.33.4-gke.1134000
- Clusters in this channel running the listed minor version have new general auto-upgrade targets. GKE can upgrade control planes and nodes to the following new versions with this release:
 - GKE upgrades clusters to the following new minor versions if there are no factors, such as [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or deprecated APIs, preventing upgrades:
 - 1.31 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - GKE upgrades clusters to the following new patch versions if no minor version upgrade is available, or if the cluster has [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - 1.32 to [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - 1.33 to [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)

**Google SecOps**

**Multi-stage queries in YARA-L**

This feature is currently in Preview.

Multi-stage queries in YARA-L are now available as a Preview feature. Multi-stage queries in YARA-L let you feed the output of one query stage directly into the input of a subsequent stage. This process gives you greater control over data transformation than single, monolithic query. They are supported in both **Dashboards** and **Search**. Multi-stage queries can contain between 1 and 4 named stages, in addition to a root stage.

For more information, see [Create multi-stage queries in YARA-L](https://docs.cloud.google.com/chronicle/docs/investigation/multi-stage-yaral).

**Google SecOps SIEM**

**Multi-stage queries in YARA-L**

This feature is currently in Preview.

Multi-stage queries in YARA-L are now available as a Preview feature. Multi-stage queries in YARA-L let you feed the output of one query stage directly into the input of a subsequent stage. This process gives you greater control over data transformation than single, monolithic query. They are supported in both **Dashboards** and **Search**. Multi-stage queries can contain between 1 and 4 named stages, in addition to a root stage.

For more information, see [Create multi-stage queries in YARA-L](https://docs.cloud.google.com/chronicle/docs/investigation/multi-stage-yaral).

**Multi-stage queries in YARA-L**

This feature is currently in Preview.

Multi-stage queries in YARA-L are now available as a Preview feature. Multi-stage queries in YARA-L let you feed the output of one query stage directly into the input of a subsequent stage. This process gives you greater control over data transformation than single, monolithic query. They are supported in both **Dashboards** and **Search**. Multi-stage queries can contain between 1 and 4 named stages, in addition to a root stage.

For more information, see [Create multi-stage queries in YARA-L](https://docs.cloud.google.com/chronicle/docs/investigation/multi-stage-yaral).

**SAP on Google Cloud**

**BigQuery Connector for SAP version 2.10**

Version 2.10 of the BigQuery Connector for SAP is generally available (GA). This version resolves the non-ASCII character handling issue in CDC replication through Pub/Sub and enhances server-side error handling.

For more information, see [What's new with BigQuery Connector for SAP](https://docs.cloud.google.com/sap/docs/bq-connector/whats-new#version-2-10).

**ABAP SDK for Google Cloud version 1.12 (On-premises or any cloud edition)**

Version 1.12 of the on-premises or any cloud edition of the ABAP SDK for Google Cloud is generally available (GA). This version lets you integrate Gemma models into your ABAP applications. In addition, the SDK improves your interaction with Gemini models by letting you control the randomness of the model's output and gain insight into the model's reasoning.

For more information, see [What's new with the on-premises or any cloud edition of the ABAP SDK for Google Cloud](https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new#version-1-12).

## October 07, 2025

**Apigee APIM Operator**

**Previously unreported customer DNS misconfigurations now result in DNS errors**

Apigee removed the automatic DNS fallback functionality that was in 1-16-0-apigee-2. This removal surfaces customer DNS misconfigurations that previously did not show as DNS errors.

See [Known Issue 445936920](https://docs.cloud.google.com/apigee/docs/release/known-issues#445936920).

**Apigee UI**

On October 7, 2025, we released an updated version of the Apigee UI.

**Output from print statements is now displayed in the Debug session viewer** A new option has been added to the transaction navigation table header in the Debug session viewer that opens the **Transaction output** window. The **Transaction output** window displays `print()` output from either _all transactions_ in the debug session, or a _specific transaction_ from the session. See [Creating a debug session](https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace#create) for details.

**Apigee X**

**Previously unreported customer DNS misconfigurations now result in DNS errors**

Apigee removed the automatic DNS fallback functionality that was in 1-16-0-apigee-2. This removal surfaces customer DNS misconfigurations that previously did not show as DNS errors.

See [Known Issue 445936920](https://docs.cloud.google.com/apigee/docs/release/known-issues#445936920).

**Apigee hybrid**

### hybrid v1.14.3

On October 7, 2025 we released an enhancement to Apigee hybrid version 1.14.3, recurring, top-up, and setup fees for Apigee hybrid monetization.

- For complete information on the contents of the v1.14.3 release, see [Apigee hybrid v1.14.3 release notes](https://docs.cloud.google.com/apigee/docs/hybrid/release-notes#hybrid_v1143).

**Recurring, top-up, and setup fees for Apigee hybrid monetization**

Apigee hybrid now supports recurring, top-up, and setup fees for monetization. For information see [Enabling monetization for Apigee hybrid](https://docs.cloud.google.com/apigee/docs/hybrid/v1.14/monetization-for-hybrid).

| Bug ID | Description |
| --- | --- |
| **419578402** | **Mint-Mart forward proxy compatible.** |

**BigQuery**

As of February 25, 2025, enhancements to the [workload management\
autoscaler](https://docs.cloud.google.com/bigquery/docs/slots-autoscaling-intro) that were announced on [July\
31, 2024](https://docs.cloud.google.com/bigquery/docs/release-notes#July_31_2024) have rolled out to all users.
These enhancements are [generally\
available](https://cloud.google.com/products#product-launch-stages) (GA).

**Bigtable**

The [Cassandra-Bigtable proxy adapter](https://cloud.google.com/bigtable/docs/migrate-from-cassandra), which lets you connect your Apache Cassandra-based applications to Bigtable, is generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

You can connect to Bigtable from Java applications and other reporting tools that support a generic JDBC adapter by using the [Bigtable JDBC driver](https://cloud.google.com/bigtable/docs/reference/jdbc). This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud CDN**

Cloud CDN provides predefined dashboards that are enabled by default for a quick
insight into system health and performance. These dashboards display key metrics
that enable you to monitor traffic distribution and cache effectiveness without
manual configuration. This feature is **Generally Available**.

For more information, see [Predefined dashboards](https://docs.cloud.google.com/cdn/docs/logging#predefined-cdn-dashboards).

**Cloud Run functions**

Cloud Run functions (1st gen) supports the [Node.js 22 runtime](https://cloud.google.com/functions/docs/runtime-support#node.js) at the [General Availability release level](https://cloud.google.com/products/#product-launch-stages).

**Colab Enterprise**

**Post-startup scripts**

[Preview](https://cloud.google.com/products#product-launch-stages): You can
use a post-startup script to perform tasks after the startup process
of your Colab Enterprise runtime. For example, you can use
a post-startup script to install specific packages or make specific
changes to your runtime's VM. For more information, see
[Use a post-startup script](https://docs.cloud.google.com/colab/docs/post-startup-script).

**Config Connector**

Config Connector version 1.136.1 is now available.

New Beta Resources (Direct Reconciler):

- [`AssetFeed`](https://cloud.google.com/config-connector/docs/reference/resource-docs/asset/assetfeed)
- [`BigQueryReservationAssignment`](https://cloud.google.com/config-connector/docs/reference/resource-docs/bigqueryreservation/bigqueryreservationassignment)
- [`CloudDeployDeliveryPipeline`](https://cloud.google.com/config-connector/docs/reference/resource-docs/clouddeploy/clouddeploydeliverypipeline)
- [`ComposerEnvironment`](https://cloud.google.com/config-connector/docs/reference/resource-docs/composer/composerenvironment)

New Fields:

- [`ComposerEnvironment`](https://cloud.google.com/config-connector/docs/reference/resource-docs/composer/composerenvironment)
 - Added `spec.storageConfig` field.
 - Added `spec.config.workloadsConfig.dagProcessor` field.
 - Added `spec.config.workloadsConfig.triggerer` field.
 - Added `spec.config.softwareConfig.webServerPluginsMode` field.
 - Added `spec.config.softwareConfig.cloudDataLineageIntegration` field.

Reconciliation Improvements:

- Introduced [Stateful Reconciliation for Direct Controllers](https://github.com/GoogleCloudPlatform/k8s-config-connector/blob/master/docs/designs/stateful-reconciliation-with-cookie.md). With stateful reconciliation, the direct controller stores a hash of the last successfully applied `.spec` in the resource's `.status`. This provides a lightweight, GitOps-safe record when a user has modified the desired state of the resource.

Bug Fixes:

- Added support for checking `etag` in spec for alpha resources.
- Fixed an issue where `CloudIdentityMembership` roles comparison would fail.
- Fixed a bug where the wrong GVK was reported in IAM controller.
- Fixed a bug where errors were swallowed when reading a Secret.
- Fixed an issue with LRO endTime in mockgcp.
- Fixed a bug in the `etag` mapper.
- Fixed a bug in the mapper generator for slice and single object map.
- Fixed a bug in the mapper generator for OneOf if the input is not proto.Message.
- Fixed an import for refs in the same package in `controllerbuilder`.

**Generative AI on Vertex AI**

The following Qwen models are available in [Model Garden](https://console.cloud.google.com/vertex-ai/publishers/qwen/model-garden/qwen-image):

- Qwen-Image
- Qwen-Image-Edit
- Qwen-Image-Edit-2509

**Save and share prompts in Vertex AI Studio**: You can now save and share prompts in Vertex AI Studio. Sharing prompts lets you collaborate with team members, ensure consistency, and build a library of effective prompts for various tasks. For more information, see [Save and share prompts](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-sharing).

**Google Kubernetes Engine**

Starting with GKE version 1.33.2-gke.1240000 and later, you can specify the
network tier (Standard or Premium) for ephemeral IP addresses used by
the `gke-l7-regional-external-managed-mc` GatewayClass. For more information,
see [Configure Network\
Tier](https://cloud.google.com/kubernetes-engine/docs/how-to/deploying-gateways#configure-network-tier).

**Google SecOps**

**Azure AD Organizational Context default parser rollback**

The recent update to the pre-built Azure AD Organizational Context ( `AZURE_AD_CONTEXT`) parser has been rolled back. This action was necessary to resolve a performance degradation issue that was introduced in the latest parser version. For more information about the exact changes and rollback timeline, see the [change log for the pre-built parser](https://docs.cloud.google.com/chronicle/docs/event-processing/manage-parser-updates#manage_parser_updates).

**Google SecOps SIEM**

**Azure AD Organizational Context default parser rollback**

The recent update to the pre-built Azure AD Organizational Context ( `AZURE_AD_CONTEXT`) parser has been rolled back. This action was necessary to resolve a performance degradation issue that was introduced in the latest parser version. For more information about the exact changes and rollback timeline, see the [change log for the pre-built parser](https://docs.cloud.google.com/chronicle/docs/event-processing/manage-parser-updates#manage_parser_updates).

**Azure AD Organizational Context default parser rollback**

The recent update to the pre-built Azure AD Organizational Context ( `AZURE_AD_CONTEXT`) parser has been rolled back. This action was necessary to resolve a performance degradation issue that was introduced in the latest parser version. For more information about the exact changes and rollback timeline, see the [change log for the pre-built parser](https://docs.cloud.google.com/chronicle/docs/event-processing/manage-parser-updates#manage_parser_updates).

**Security Command Center**

Google Cloud console pages for all Security Command Center tiers have been enhanced.

- The following changes were made to all service tiers—Standard, Premium,
and Enterprise:

 - You can refresh findings in the **Finding query results** panel.
 - The **JSON** tab on the detail pane of the **Findings** page displays the raw
 findings JSON object, making it compatible with APIs.
 - Autocompletion of a query in the **Findings** page query editor is improved.
 - The **Findings > Quick filters** panel shows default
 values if there is an error fetching results.
 - The **Findings > Quick filters** panel shows separate
 **State** and **Mute** filter sections.
- The following changes were made to the Enterprise service tier:

 - Added support for the **Vulnerabilities** page.
 - Added support for security marks.
 - Added support for the **Threats** dashboard on the **Risk overview** page.
 - The finding detail panel on the **Issues** page is updated. Open the panel
 using the **View details** button when viewing a toxic combination issue type.
 - Additional query operators and query functions are available.
 - The opt-out banner is no longer available.

## October 06, 2025

**Access Transparency**

Vertex AI Agent Engine is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**AlloyDB for PostgreSQL**

AlloyDB supports the `tds_fdw` extension, which provides a foreign data wrapper
for accessing databases—such as Microsoft SQL Server and Sybase—that
use the Tabular Data Stream (TDS) protocol. For more information, see [Supported database extensions](https://cloud.google.com/alloydb/docs/reference/extensions). This feature is
[generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**BigQuery**

The [`INFORMATION_SCHEMA.SHARED_DATASET_USAGE` view](https://docs.cloud.google.com/bigquery/docs/information-schema-shared-dataset-usage#schema)
now includes the following schema fields to support usage metrics for
external tables and routines:

- `shared_resource_id`: the ID of the queried resource
- `shared_resource_type`: the type of the queried resource
- `referenced_tables`: Contains `project_id`,
`dataset_id`, `table_id`, and `processed_bytes`
fields of the base table.

These fields are
[generally available](https://cloud.google.com/products#product-launch-stages) (GA).

The BigQuery Data Transfer Service can now [transfer reporting data from Google Analytics 4](https://docs.cloud.google.com/bigquery/docs/google-analytics-4-transfer)
into BigQuery. You can also include custom reports from
Google Analytics 4 in your data transfer. This feature is
[generally available](https://cloud.google.com/products#product-launch-stages) (GA).

The BigQuery Data Transfer Service can now transfer data from the
following data sources:

- [PayPal](https://docs.cloud.google.com/bigquery/docs/paypal-transfer)
- [Stripe](https://docs.cloud.google.com/bigquery/docs/stripe-transfer)

Transfers from these data sources are supported in [preview](https://cloud.google.com/products/#product-launch-stages).

You can now set the priority of BigQuery jobs initiated by
Dataform workflows to run queries as interactive jobs that start
running as quickly as possible or as batch jobs with lower priority. For more
information, see
[Create a pipeline schedule](https://docs.cloud.google.com/bigquery/docs/schedule-pipelines#create-schedule)
and
[InvocationConfig](https://docs.cloud.google.com/dataform/reference/rest/v1/InvocationConfig).
This feature is
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

Starting March 17, 2026, the BigQuery Data Transfer Service will require the
`bigquery.datasets.setIamPolicy` and the `bigquery.datasets.getIamPolicy`
permissions on the target dataset to create or update a transfer configuration.
For more information, see [Changes to dataset-level access controls](https://docs.cloud.google.com/bigquery/docs/dataset-access-control).

**Bigtable**

You can optimize storage with Bigtable [tiered storage](https://cloud.google.com/bigtable/docs/tiered-storage), reduce storage costs, and retain data for longer. This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud Load Balancing**

Percentage-based request mirroring is now supported for the global and regional external Application Load Balancers (classic is not supported). By default, the mirrored backend service receives all requests, even if the original traffic is being split between multiple weighted backend services. You
can now configure the mirrored backend service to receive only a percentage of the
requests by using the `mirrorPercent` flag to specify the percentage of
requests to be mirrored, expressed as a value between 0 and 100.0.

For an example, see [Set up traffic management for regional external Application Load Balancers](https://cloud.google.com/load-balancing/docs/https/setting-up-reg-traffic-mgmt#mirror_traffic).

This feature is available in **General availability**.

**Cloud Run**

Support for [applying maximum instance configuration](https://cloud.google.com/run/docs/configuring/max-instances#service-vs-revision-level) at the service level is in General Availability (GA).

**Cloud SQL for PostgreSQL**

You can now assess the upgrade readiness of your Cloud SQL for PostgreSQL instances before a major version upgrade by running a precheck. This precheck either confirms your instance can be upgraded, or lists issues and their solutions that need to be fixed prior to upgrading. For more information, see [Assess upgrade readiness for your instance](https://cloud.google.com/sql/docs/postgres/upgrade-major-db-version-inplace#precheck).

**Cloud SQL for SQL Server**

You can now use [advanced disaster recovery (DR)](https://cloud.google.com/sql/docs/sqlserver/intro-to-cloud-sql-disaster-recovery#advanced-dr) for your Private Service Connect (PSC) enabled Cloud SQL Enterprise Plus edition instances. With advanced DR, you can:

- Designate a cross-region disaster recovery (DR) replica
- Perform a cross-region replica failover for disaster recovery
- Restore your original deployment by using zero-data loss switchover

You can also use switchover to simulate disaster recovery without data loss. For more information, see [Use advanced disaster recovery (DR)](https://cloud.google.com/sql/docs/sqlserver/use-advanced-disaster-recovery). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Compute Engine**

The Google Cloud optimized ( `-optimized-gcp`) and accelerated
( `optimized-gcp-nvidia-*`) versions of the Rocky Linux images now include the
[CIQ SIG/Cloud Next repository](https://docs.ciq.com/rlc/ciq-sig-cloud-next/).
This repository provides a cloud-optimized kernel. Additionally, the accelerated
images now also include the [CIQ SIG/Cloud Next Nonfree\
repository](https://gitlab.com/ctrl-iq-public/sig-cloud-next/next-nonfree),
which provides access to proprietary GPU drivers for the cloud-optimized kernel.

This update is applied to images created on or after September 12, 2025.

For more information about Rocky Linux OS images, see [Rocky\
Linux](https://docs.cloud.google.com/compute/docs/images/os-details#rocky_linux) on
the operating system details page.

**Container Optimized OS**

### cos-beta-125-19216-0-76

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.46](https://cos.googlesource.com/third_party/kernel/+/63e0810f15dbfa9fb8126501f54ab3cfb234ca55) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.76/lakitu/gpu_driver_versions.textproto) |

Configured the cos-gpu-installer to use R580 drivers as the
default GPU drivers.

Add support for NVIDIA MFT Tools v4.33.0.

Updated dev-python/urllib3 to v1.26.18 and fixed CVE-2025-50181.

Updated dev-python/jinja to v3.1.6. This resolves
CVE-2024-56326, CVE-2024-56201 and CVE-2025-27516.

Fixed CVE-2025-39913 in the Linux kernel.

Fixed CVE-2025-39914 in the Linux kernel.

Fixed CVE-2025-39911 in the Linux kernel.

Fixed CVE-2025-39926 in the Linux kernel.

Fixed CVE-2025-39917 in the Linux kernel.

Fixed CVE-2025-22106 in the Linux kernel.

Fixed KCTF-1b34cbb in the Linux kernel.

Fixed CVE-2025-39886 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811504 -> 811450

### cos-121-18867-199-88

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/b1375912423c5d03f213ed57baff26d12a3d6d79) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.88/lakitu/gpu_driver_versions.textproto) |

Add support for NVIDIA MFT Tools v4.33.0.

Fixed CVE-2025-50181 in dev-python/urllib3.

Fixed CVE-2025-39914 in the Linux kernel.

Fixed CVE-2025-39913 in the Linux kernel.

Fixed CVE-2025-39911 in the Linux kernel.

Fixed CVE-2025-22106 in the Linux kernel.

Fixed KCTF-1b34cbb in the Linux kernel.

Fixed CVE-2025-39882 in the Linux kernel.

Fixed CVE-2025-39886 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811826 -> 811724

### cos-117-18613-339-84

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/82b411b602e6c923c1828944e6d849ba41f1eaa1) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.84/lakitu/gpu_driver_versions.textproto) |

Add support for NVIDIA MFT Tools v4.33.0.

Fixed CVE-2025-50181 in dev-python/urllib3.

Fixed CVE-2025-39914 in the Linux kernel.

Fixed CVE-2025-39913 in the Linux kernel.

Fixed CVE-2025-39911 in the Linux kernel.

Fixed CVE-2025-22106 in the Linux kernel.

Fixed KCTF-1b34cbb in the Linux kernel.

Fixed CVE-2025-39882 in the Linux kernel.

Fixed CVE-2025-39886 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811817 -> 811788

### cos-dev-129-19302-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.49](https://cos.googlesource.com/third_party/kernel/+/bca084acf36df7105bde6e24bdee99b4cc82df6b) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19302.0.0/lakitu/gpu_driver_versions.textproto) |

Updated the Linux kernel to v6.12.49.

Configured the cos-gpu-installer to use R580 drivers as the
default GPU drivers.

Add support for NVIDIA MFT Tools v4.33.0.

Updated dev-python/jinja to v3.1.6. This resolves
CVE-2024-56326, CVE-2024-56201 and CVE-2025-27516.

Runtime sysctl changes:

- Changed: fs.file-max: 811490 -> 811493
- Changed: net.ipv4.udp\_mem: 188034 250715 376068 -> 188034 250714 376068

### cos-113-18244-448-63

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.151](https://cos.googlesource.com/third_party/kernel/+/9264165a8b85e3d390b9b1627029eb486d0b5a77) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.63/lakitu/gpu_driver_versions.textproto) |

Fixed CVE-2025-50181 in dev-python/urllib3.

Fixed CVE-2025-39914 in the Linux kernel.

Fixed CVE-2025-39913 in the Linux kernel.

Fixed KCTF-1b34cbb in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812039 -> 811950

**Dataform**

You can now use custom constraints with Organization Policy to provide more
granular control over specific fields for some Dataform
resources. For more information, see
[Create custom organization policy constraints](https://docs.cloud.google.com/dataform/docs/create-custom-constraints).
This feature is
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

You can now set the priority of BigQuery jobs in Dataform
to run queries as interactive jobs that start running as quickly as possible
or as batch jobs with lower priority. For more information, see
[Create a workflow configuration](https://docs.cloud.google.com/dataform/docs/schedule-runs#create-workflow-configuration)
and
[InvocationConfig](https://docs.cloud.google.com/dataform/reference/rest/v1/InvocationConfig).
This feature is
[generally available](https://cloud.google.com/products#product-launch-stages)
(GA).

**Dataproc**

**Dataproc on Compute Engine:** The following diagnostic properties are now enabled by default for new Dataproc clusters created with **2.0+** image versions:

- `dataproc:diagnostic.capture.enabled`: Collects [checkpoint diagnostic data](https://cloud.google.com/dataproc/docs/support/diagnose-clusters#checkpoint_diagnostic_data) in the cluster [temp bucket](https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/staging-bucket).
- `dataproc:dataproc.logging.extended.enabled`: Collects logs for the [Knox, Zeppelin, Ranger-usersync, Jupyter\_notebook, Jupyter\_kernel\_gateway components](https://cloud.google.com/dataproc/docs/concepts/components/overview) and the [Spark History-Server](https://cloud.google.com/dataproc/docs/concepts/jobs/history-server) in [Cloud Logging](https://cloud.google.com/dataproc/docs/guides/logging#cluster-logs).
- `dataproc:dataproc.logging.syslog.enabled`: Collects VM syslogs in [Cloud Logging](https://cloud.google.com/dataproc/docs/guides/logging#cluster-logs).

**Note:** To disable any of these features, set the corresponding property to `false` during cluster creation.

To continue using the [Ops Agent](https://cloud.google.com/stackdriver/docs/solutions/agents/ops-agent) initialization action [`opsagent.sh`](https://github.com/GoogleCloudDataproc/initialization-actions/blob/main/opsagent/opsagent.sh) to ingest syslogs from Dataproc cluster nodes, do one of the following:

- **Recommended:** Use [`opsagent_nosyslog.sh`](https://github.com/GoogleCloudDataproc/initialization-actions/blob/main/opsagent/opsagent_nosyslog.sh) since
VM syslogs are emitted by default from Dataproc clusters.
- Set the `dataproc:dataproc.logging.syslog.enabled=false` and continue using [`opsagent.sh`](https://github.com/GoogleCloudDataproc/initialization-actions/blob/main/opsagent/opsagent.sh)
to ingest syslogs.

New [Serverless for Apache Spark runtime versions](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/dataproc-serverless-versions):

- 2.3.13
- 3.0.0-RC5

**Serverless for Apache Spark:** Upgraded Apache Spark to version [3.5.3](https://spark.apache.org/releases/spark-release-3-5-3.html) in the latest [2.3](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/spark-runtime-versions#spark_runtime_version_23) Serverless for Apache Spark runtime versions.

**Document AI**

[Custom extractor](https://docs.cloud.google.com/document-ai/docs/ce-with-genai) model
`pretrained-foundation-model-v1.5.1-2025-08-07` with improved adaptive few-shot
learning is available as Release Candidate
( [Preview](https://cloud.google.com/products/#product-launch-stages)).

**Firestore in Datastore mode**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-datastore](https://github.com/googleapis/java-datastore)

#### [2.32.2](https://github.com/googleapis/java-datastore/compare/v2.32.1...v2.32.2) (2025-10-04)

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.3 ( [#1973](https://github.com/googleapis/java-datastore/issues/1973)) ( [141ec94](https://github.com/googleapis/java-datastore/commit/141ec943cd6e619a64a48e14053119aeb5238817))

**Generative AI on Vertex AI**

**Updated pricing for Vertex AI Agent Engine**: Starting on **November 6, 2025**, Vertex AI Agent Engine Runtime will start charging for runtime usage for the following regions:

- `asia-southeast1` (Singapore)
- `australia-southeast2` (Melbourne)
- `europe-west2` (London)
- `europe-west3` (Frankfurt)
- `europe-west4` (Netherlands)

For more details, see [Pricing](https://cloud.google.com/vertex-ai/pricing#agent_engine) for Vertex AI Agent Engine.

**Access Transparency for Vertex AI Agent Engine**: Access Transparency is now available for Vertex AI Agent Engine. For more information, see the overview for [Enterprise security](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview#enterprise_security).

**Access Transparency for Vertex AI Agent Engine**: Access Transparency is now available for Vertex AI Agent Engine. For more information, see the overview for [Enterprise security](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview#enterprise_security).

**Google SecOps**

**Advanced BigQuery Export**

This feature is in preview.

This feature is available for Google SecOps Enterprise Plus customers only.

Advanced BigQuery Export automatically provisions and manages essential Google SecOps datasets in a secure, Google-managed BigQuery project. You gain secure, read-only access to this data through a BigQuery linked dataset, which appears directly in your own Google Cloud project. This functionality lets you query your security data as if it were stored locally, but without the overhead of managing the data pipeline or storage.

For details, see [Use Advanced BigQuery Export](https://docs.cloud.google.com/chronicle/docs/reports/bigquery-export).

**Google SecOps SIEM**

**Advanced BigQuery Export**

This feature is in preview.

This feature is available for Google SecOps Enterprise Plus customers only.

Advanced BigQuery Export automatically provisions and manages essential Google SecOps datasets in a secure, Google-managed BigQuery project. You gain secure, read-only access to this data through a BigQuery linked dataset, which appears directly in your own Google Cloud project. This functionality lets you query your security data as if it were stored locally, but without the overhead of managing the data pipeline or storage.

For details, see [Use Advanced BigQuery Export](https://docs.cloud.google.com/chronicle/docs/reports/bigquery-export).

**Looker**

**Looker 25.18** is expected to include the following changes, features, and fixes:

- Expected Looker (original) deployment start: **Tuesday, October 7, 2025**

- Expected Looker (original) final deployment and download available: **Thursday, October 16, 2025**

- Expected Looker (Google Cloud core) deployment start: **Tuesday, October 7, 2025**

- Expected Looker (Google Cloud core) final deployment: **Monday, October 20, 2025**


You can now set the Auto Resize Value setting on single value visualizations. This setting has no effect if the Smart Single Value Text Size setting is enabled on the Admin > General Settings page.

The Athena JDBC driver version has been upgraded from 2.1.5 to 2.2.2. The Athena JDBC driver is used for connections to [Amazon Athena](https://cloud.google.com/looker/docs/db-config-amazon-athena).

Conversational Analytics users with the `save_agents` permission can now [share data agents](https://cloud.google.com/looker/docs/studio/conversational-data-agents-looker), which lets other users chat with the data agent and its Explores. (This release note was added on October 9, 2025.)

Looker 25.18 contains the following accessibility improvements:

- You can navigate drill menus by using a keyboard.

- When you select a button toggle with a keyboard, the focus ring uses more contrasting colors.

- You can switch button toggles on or off by using the Enter key.

- When you use a keyboard to select a Look, dashboard, or folder that's inside a folder, a focus ring will appear around the selected item.

- You can now use a keyboard to edit boards.

- You can now use the keyboard to access LookML field definitions in the field picker.

- The Alerts dialog is now compatible with screen readers.

- The Series tab of the visualization editor is now compatible with screen readers.

- Tile notes are now added to ARIA descriptions.

- Actions for pivot columns are now accessible with a keyboard.

- The color contrast has been improved on large text boxes such as the custom filter editor.

- The options in the visualization settings panel now have names that can be read by screen readers.

- The state of expanded dialogs on the Explore page, such as the field picker and visualization settings panel, can now be read by screen readers.


An issue has been fixed where, when dashboard filters were updated, column widths could resize on table visualizations that included pivoted values. This feature now performs as expected.

An issue has been fixed where non-string values that were entered in the expression element of the `dynamic_fields` section of a LookML dashboard could cause the LookML validator to crash. This feature now performs as expected.

An issue has been fixed where subtotal values could display incorrect values after a filter was added or updated. This feature now performs as expected.

An issue has been fixed where, when dashboard filters were updated, table visualizations could get incorrectly cropped to exclude the Total row and scroll bar. This feature now performs as expected.

An issue has been fixed where the Collapse Subtotal toggle wasn't collapsing subtotals on table visualizations. This feature now performs as expected.

An issue has been fixed where the maximum column limit warning could obscure the contents of a visualization. This feature now performs as expected.

An issue has been fixed where users couldn't sort tables that included pivoted values. This feature now performs as expected.

LookML dashboards that aren't deployed to production can no longer be moved into folders other than the LookML Dashboards folder.

LookML project parse errors now include the LookML file path as well as the line number of the error.

An issue has been fixed where Databricks connections that used OAuth could not be saved if the password field was blank. You can now use OAuth without entering a password on the connections page.

An issue has been fixed where users were sometimes unable to add line breaks to table calculations. This feature now performs as expected.

An issue has been fixed where certain countries would not be displayed when a custom TopoJSON file was used. The following country names are now supported:

- Czechia for Czech Republic
- Eswatini for Swaziland
- Brunei Darussalam for Brunei
- North Macedonia for Macedonia
- Timor-Leste for East Timor

The Prerender iframes for custom visualizations feature is now generally available on the Admin > Content Guardrails page.

The Smart single value text size feature is now generally available on the Admin > General Settings page.

The API endpoint `search_lookml_dashboards` is now generally available. This endpoint is similar to the `search_dashboards` endpoint except that it searches LookML dashboards instead of user-defined dashboards.

The Data History Playback feature is now generally available on the Admin > Settings page.

The Reduce Filter Queries feature is now generally available on the Admin > Settings page.

Looker admins can no longer create or edit individual users' API keys. Instead, from the Admin > Users page, admins can enable users to manage their own API keys. Once a user has API key management enabled, they can create, view, edit, and delete their API keys from their Looker account page. **Note:** This item was changed on October 9, 2025 to specify that it supports Looker (Google Cloud core) only.

The Prerender iframes for custom visualizations feature is now out of Labs and generally available on the Admin > Content Guardrails page.

The Smart single value text size feature is now out of Labs and generally available on the Admin > General Settings page.

The API endpoint `search_lookml_dashboards` is now out of Labs and generally available. This endpoint is similar to the `search_dashboards` endpoint except that it searches LookML dashboards instead of user-defined dashboards.

The Data History Playback Labs feature is is now out of Labs and generally available on the Admin > Settings page.

The Reduce Filter Queries Labs feature is now is now out of Labs and generally available on the Admin > Settings page.

**Organization Policy**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Dataform resources. For more information, see [Create custom organization policy constraints](https://cloud.google.com/dataform/docs/create-custom-constraints). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Resource Manager**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Dataform resources. For more information, see [Create custom organization policy constraints](https://cloud.google.com/dataform/docs/create-custom-constraints). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

## October 05, 2025

**Google SecOps**

**New parser documentation now available**

New parser documentation is available to help you ingest and normalize logs from the following sources:

- [Collect AlphaSOC alert logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/asoc-alert)
- [Collect AlphaSOC alert logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/rippling-activitylogs)
- [Collect Cisco vManage SD-WAN logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/cisco-sdwan)
- [Collect Citrix Analytics logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-analytics)
- [Collect Citrix Monitor Service logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-ms)
- [Collect Citrix StoreFront logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-storefront)
- [Collect Delinea SSO logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/delinea-sso)
- [Collect SailPoint IAM logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sailpoint-iam)
- [Collect Sentry logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sentry)
- [Collect Snipe-IT logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snipe-it)
- [Collect Sophos AV logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-av)
- [Collect Sophos Capsule8 logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-cap8)
- [Collect Sophos DHCP logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-dhcp)
- [Collect Sophos Intercept EDR logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-edr)
- [Collect Swimlane Platform logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/swimlane)
- [Collect Symantec WSS logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-wss)
- [Collect Tailscale logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tailscale)
- [Collect Tanium Asset logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-asset)
- [Collect Tanium audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-audit)
- [Collect Tanium Comply logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-comply)
- [Collect Tanium Discover logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-discover)
- [Collect Tanium Insight logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-insight)
- [Collect Tanium Integrity Monitor logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-im)
- [Collect Tanium Patch logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-patch)
- [Collect Tanium Question logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-question)
- [Collect Tanium Reveal logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-reveal)
- [Collect Tanium Stream logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-stream)
- [Collect Tanium Threat Response logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-tr)
- [Collect TeamViewer logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/teamviewer)
- [Collect Tines audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tines)

**Google SecOps SIEM**

**New parser documentation now available**

New parser documentation is available to help you ingest and normalize logs from the following sources:

- [Collect AlphaSOC alert logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/asoc-alert)
- [Collect AlphaSOC alert logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/rippling-activitylogs)
- [Collect Cisco vManage SD-WAN logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/cisco-sdwan)
- [Collect Citrix Analytics logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-analytics)
- [Collect Citrix Monitor Service logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-ms)
- [Collect Citrix StoreFront logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-storefront)
- [Collect Delinea SSO logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/delinea-sso)
- [Collect SailPoint IAM logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sailpoint-iam)
- [Collect Sentry logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sentry)
- [Collect Snipe-IT logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snipe-it)
- [Collect Sophos AV logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-av)
- [Collect Sophos Capsule8 logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-cap8)
- [Collect Sophos DHCP logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-dhcp)
- [Collect Sophos Intercept EDR logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-edr)
- [Collect Swimlane Platform logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/swimlane)
- [Collect Symantec WSS logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-wss)
- [Collect Tailscale logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tailscale)
- [Collect Tanium Asset logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-asset)
- [Collect Tanium audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-audit)
- [Collect Tanium Comply logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-comply)
- [Collect Tanium Discover logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-discover)
- [Collect Tanium Insight logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-insight)
- [Collect Tanium Integrity Monitor logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-im)
- [Collect Tanium Patch logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-patch)
- [Collect Tanium Question logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-question)
- [Collect Tanium Reveal logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-reveal)
- [Collect Tanium Stream logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-stream)
- [Collect Tanium Threat Response logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-tr)
- [Collect TeamViewer logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/teamviewer)
- [Collect Tines audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tines)

**New parser documentation now available**

New parser documentation is available to help you ingest and normalize logs from the following sources:

- [Collect AlphaSOC alert logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/asoc-alert)
- [Collect AlphaSOC alert logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/rippling-activitylogs)
- [Collect Cisco vManage SD-WAN logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/cisco-sdwan)
- [Collect Citrix Analytics logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-analytics)
- [Collect Citrix Monitor Service logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-ms)
- [Collect Citrix StoreFront logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/citrix-storefront)
- [Collect Delinea SSO logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/delinea-sso)
- [Collect SailPoint IAM logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sailpoint-iam)
- [Collect Sentry logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sentry)
- [Collect Snipe-IT logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snipe-it)
- [Collect Sophos AV logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-av)
- [Collect Sophos Capsule8 logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-cap8)
- [Collect Sophos DHCP logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-dhcp)
- [Collect Sophos Intercept EDR logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sophos-edr)
- [Collect Swimlane Platform logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/swimlane)
- [Collect Symantec WSS logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-wss)
- [Collect Tailscale logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tailscale)
- [Collect Tanium Asset logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-asset)
- [Collect Tanium audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-audit)
- [Collect Tanium Comply logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-comply)
- [Collect Tanium Discover logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-discover)
- [Collect Tanium Insight logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-insight)
- [Collect Tanium Integrity Monitor logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-im)
- [Collect Tanium Patch logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-patch)
- [Collect Tanium Question logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-question)
- [Collect Tanium Reveal logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-reveal)
- [Collect Tanium Stream logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-stream)
- [Collect Tanium Threat Response logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tanium-tr)
- [Collect TeamViewer logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/teamviewer)
- [Collect Tines audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/tines)

Release 6.3.63 is being rolled out to the first phase of regions as listed [here](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains internal and customer bug fixes.

**Google SecOps SOAR**

Release 6.3.63 is being rolled out to the first phase of regions as listed [here](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains internal and customer bug fixes.

## October 04, 2025

**Google SecOps SIEM**

[Release 6.3.62](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#September_28_2025) is now available for all regions.

**Google SecOps SOAR**

[Release 6.3.62](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#September_28_2025) is now available for all regions.

## October 03, 2025

**Access Approval**

NCC Gateway is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Access Transparency**

NCC Gateway is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Capacity Planner**

**Preview:** Capacity Planner supports the following:

- Usage and forecast data for Hyperdisk volumes
- Usage and forecast data for Persistent Disk and Hyperdisk volume IOPS and throughput
- Usage data for Spot VMs

For more information, see [View usage and forecast data](https://docs.cloud.google.com/capacity-planner/docs/view-data).

**Cloud SQL for PostgreSQL**

Cloud SQL for PostgreSQL now supports PostgreSQL version 18 in [Preview](https://cloud.google.com/products#product-launch-stages).

PostgreSQL 18 is a newly supported version. We strongly recommend that you review the changes in the release and validate the readiness of your instance thoroughly prior to upgrading your instance to this version.

The following information applies to flags and extensions for PostgreSQL 18:

**Flags**

The following new flags are available for PostgreSQL 18 only:

- `autovacuum_vacuum_max_threshold`
- `autovacuum_worker_slots`
- `enable_distinct_reordering`
- `enable_self_join_elimitation`
- `io_max_concurrency`
- `io_method`
- `io_workers`
- `log_lock_failures`
- `max_active_replecation_origins`
- `track_cost_delay_timing`
- `vacuum_max_eager_freeze_failure_rate`
- `vacuum_truncate`

For more information, see [Configure database flags](https://cloud.google.com/sql/docs/postgres/flags).

**Extensions**

The following extensions aren't available for PostgreSQL 18:

- `pgRouting`
- `plpgsql_check`
- `pg_hint_plan`
- `pgrouting`
- `anonymizer`
- `pg_wait_sampling`
- `tds_fdw`

For more information, see [Configure PostgreSQL extensions](https://cloud.google.com/sql/docs/postgres/extensions).

To create a new instance using PostgreSQL 18, see [Create instances](https://cloud.google.com/sql/docs/postgres/create-instance).

**Confidential Space**

New Confidential Space images (251000 and 251001) are now available.

**Dataproc**

New [Dataproc on Compute Engine subminor image versions](https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-version-clusters):

- 2.0.150-debian10, 2.0.150-ubuntu18, 2.0.150-rocky8
- 2.1.99-debian11, 2.1.99-ubuntu20, 2.1.99-ubuntu20-arm, 2.1.99-rocky8
- 2.2.67-debian12, 2.2.67-ubuntu22, 2.2.67-ubuntu22-arm, 2.2.67-rocky9
- 2.3.14-debian12, 2.3.14-ubuntu22, 2.3.14-ubuntu22-arm, 2.3.14-ml-ubuntu22, 2.3.14-rocky9

**Google Cloud VMware Engine**

This is to notify you about upcoming changes in licensing model with Google Cloud VMware Engine following [Broadcom's recent announcement](https://blogs.vmware.com/cloud-foundation/2025/08/29/vmware-cloud-foundation-cloud-on-your-terms/) to move to a "bring your own" subscription model for VMware Cloud Foundation (VCF).

You can renew or add additional capacity of VMware Engine nodes with VCF-license included until **October 15, 2025**. After that, Google Cloud will not be able to sell new VMware Engine VCF license-included nodes. You can buy new VMware Engine BYOL nodes and use them with "bring your own" VCF subscriptions (purchased by you from Broadcom) for new capacity after **October 15, 2025**.

For any questions, please reach out to your Google Cloud sales team, who can help review your specific scenarios, discuss the implications of these changes for your organization, and help you manage this transition.

For more details, see the [October 3, 2025](https://docs.cloud.google.com/vmware-engine/docs/service-announcements#2025-10-03) service announcement.

**Google SecOps**

**Customer-managed encryption key compliance now includes support for data tables**

Google SecOps has expanded its coverage of Customer-Managed Encryption Key
(CMEK) compliance to now include support for data tables.

For more information, see
[CMEK for Google SecOps](https://docs.cloud.google.com/chronicle/docs/secops/cmek_for_secops).

**Google SecOps SIEM**

**Customer-managed encryption key compliance now includes support for data tables**

Google SecOps has expanded its coverage of Customer-Managed Encryption Key
(CMEK) compliance to now include support for data tables.

For more information, see
[CMEK for Google SecOps](https://docs.cloud.google.com/chronicle/docs/secops/cmek_for_secops).

**Customer-managed encryption key compliance now includes support for data tables**

Google SecOps has expanded its coverage of Customer-Managed Encryption Key
(CMEK) compliance to now include support for data tables.

For more information, see
[CMEK for Google SecOps](https://docs.cloud.google.com/chronicle/docs/secops/cmek_for_secops).

**Organization Policy**

Select Workload Identity Federation resources let you use custom constraints to define your own restrictions on Google Cloud services. To learn which Workload Identity Federation resources support custom constraints and to view sample use cases, see [Use custom organization policies for Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation-custom-constraints).

This feature is available in [General Availability](https://cloud.google.com/products#product-launch-stages).

**Resource Manager**

Select Workload Identity Federation resources let you use custom constraints to define your own restrictions on Google Cloud services. To learn which Workload Identity Federation resources support custom constraints and to view sample use cases, see [Use custom organization policies for Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation-custom-constraints).

This feature is available in [General Availability](https://cloud.google.com/products#product-launch-stages).

**SAP on Google Cloud**

**New SAP certification for operating system: RHEL for SAP 9.6**

For use with SAP HANA and SAP NetWeaver on Google Cloud, SAP has certified the operating system Red Hat Enterprise Linux (RHEL) for SAP 9.6.

For more information about SAP-certified operating systems, see:

- [Certified operating systems for SAP HANA](https://docs.cloud.google.com/sap/docs/sap-hana-os-support#quick_reference_table)
- [Certified operating systems for SAP NetWeaver](https://docs.cloud.google.com/sap/docs/netweaver-os-support#quick_reference_table)

## October 02, 2025

**Apigee Advanced API Security**

On October 2, 2025 we released an updated version of Advanced API Security Abuse Detection

**Note:** Rollouts of this release to production instances will begin within two business days and may take four or more business days to complete across all Google Cloud zones. Your instances may not have the feature available until the rollout is complete.

**Introduction of exclusion lists for Abuse Detection and incidents**

You can now specify CIDR ranges and IP addresses to exclude from future incident reports. Use this feature to exclude traffic known to be safe, such as requests related to automated testing.

The new functionality includes the ability to create and manage multiple "exclusion lists" which define traffic to exclude and the reasons it is excluded.

**Note:** Exclusion lists are not available for VPC-SC customers at this time.

For usage information, see [Exclude traffic from abuse detection](https://docs.cloud.google.com/apigee/docs/api-security/abuse-detection#exclude-traffic-from-abuse-detection) in the documentation.

**BigQuery**

You can now use the [notebook gallery](https://docs.cloud.google.com/bigquery/docs/notebooks-introduction#notebook_gallery)
in the BigQuery web UI as your central hub for discovering and using prebuilt notebook
templates. This feature is in [preview](https://cloud.google.com/products/#product-launch-stages).

**Cloud Monitoring**

Application Monitoring is now
[generally available (GA)](https://cloud.google.com/products#product-launch-stages).
Application Monitoring lets you monitor the resources and infrastructure from
the perspective of an [App Hub](https://docs.cloud.google.com/app-hub/docs/overview) application. The
out-of-the-box dashboards that Application Monitoring creates can help you
understand how your application's resources are performing, and they can help
you diagnose issues.

- [Application Monitoring overview](https://docs.cloud.google.com/monitoring/docs/about-application-monitoring)
provides a brief overview of this feature.
- [Set up application monitoring](https://docs.cloud.google.com/monitoring/docs/setup-application-monitoring)
describes how to configure an observability scope so that you have an
aggregated view of your log, metric, and trace data.
- [View application telemetry](https://docs.cloud.google.com/monitoring/docs/application-monitoring)
describes the labels attached to your telemetry data and provides guidance
about how to explore the OOTB dashboards.
- [Supported infrastructure](https://docs.cloud.google.com/monitoring/docs/application-monitoring-services).

**Compute Engine**

Version `20250930.01` of the guest agent, which introduces the plugin-based
architecture to Debian 11, is now available.

For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

**Gemini Enterprise**

**Google Agentspace: Configure prompt chips**

You can create, delete, edit, and enable or disable Google-provided and custom prompts that provide better guidance to your users.

For more information, see [Configure prompt chips](https://cloud.google.com/agentspace/docs/configure-prompt-chips).

**Google Agentspace: Generate images using Nano Banana (GA)**

Image generation and editing with Nano Banana (Gemini 2.5 Flash Image) is generally available (GA) in Google Agentspace across Global, EU, and US multi-regions.

For more information on generating images, see [Generate an image](https://cloud.google.com/agentspace/docs/assistant-analyze#generate_an_image).

**Generative AI on Vertex AI**

**[Gemini 2.5 Flash Image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash#image-generation)** ( `gemini-2.5-flash-image`) is now generally available. This GA release adds support for aspect ratio controls, image-only response modality, regional endpoints, [support for batch predictions](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/batch-prediction-gemini), [image generation from multiple reference images](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-generation#image-generation), and [improved multi-turn image editing](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-editing#multi-turn-editing).

See [Gemini 2.5 Flash Image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash#image) for more information.

**[Gemini 2.5 Flash Image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash#image-generation)** ( `gemini-2.5-flash-image`) is now generally available. This GA release adds support for aspect ratio controls, image-only response modality, regional endpoints, [support for batch predictions](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/batch-prediction-gemini), [image generation from multiple reference images](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-generation#image-generation), and [improved multi-turn image editing](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-editing#multi-turn-editing).

See [Gemini 2.5 Flash Image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash#image) for more information.

**Google Gen AI SDK in C# Preview**

[Preview](https://cloud.google.com/products#product-launch-stages): The Google Gen AI SDK is available in C#. See [googleapis/dotnet-genai](https://github.com/googleapis/dotnet-genai).

This release includes support for `GenerateContentAsync`, `GenerateContentStreamAsync`, `GenerateImagesAsync`, and three Live APIs, which includes `SendClientContentAsync`, `SendRealtimeInputAsync`, and `SendToolResponseAsync`.

**Google Distributed Cloud (software only) for VMware**

Google Distributed Cloud (software only) for VMware 1.33.100-gke.89 is now available for [download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/downloads). To upgrade, see [Upgrade a cluster](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/upgrading). Distributed Cloud 1.33.100-gke.89 runs on Kubernetes v1.33.4-gke.900.

If you are using a third-party storage vendor, check the [GDC Ready storage partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document to make sure the storage vendor has already passed the qualification for this release.

After a release, it takes approximately 7 to 14 days for the version to become available for use with [GKE On-Prem API clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/cluster-lifecycle-management-tools): the Google Cloud console, the gcloud CLI, and Terraform.

The following issues were fixed in 1.33.100-gke.89:

- Fixed vulnerabilities listed in [Vulnerability fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/vulnerabilities).

**Google Distributed Cloud (software only) for bare metal**

Google Distributed Cloud for bare metal 1.33.100-gke.89 is now available for
[download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/downloads). To
upgrade, see [Upgrade\
clusters](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade).
Distributed Cloud for bare metal 1.33.100-gke.89 runs on
Kubernetes v1.33.4-gke.900.

After a release, it takes approximately 7 to 14 days for the version to become
available for installations or upgrades with the [GKE On-Prem API\
clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/installing/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

If you use a third-party storage vendor, check the [Ready storage\
partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document
to make sure the storage vendor has already passed the qualification for this
release of Distributed Cloud for bare metal.

The following issues were fixed in 1.33.100-gke.89:

- Fixed an issue where the cluster restore process leaves the Kubelet
certificate files as regular files instead of symbolic links, preventing
certificate rotation.

- Fixed the `etcd-cleanup` job timeout issue caused by the use of incorrect
certificates.

- This patch release doesn't include new [fixes for specific, externally-cited\
vulnerabilities](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities).


For information about the latest known issues, see [Google Distributed Cloud for\
bare metal known\
issues](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/troubleshooting/known-issues)
in the Troubleshooting section.

**Google Kubernetes Engine**

#### (2025-R41) Version updates

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2740000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1979000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2610000
 - 1.28.15-gke.2730000
 - 1.29.15-gke.1835000
 - 1.29.15-gke.1971000
 - 1.30.14-gke.1130000
 - 1.31.12-gke.1110000
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R41) Version updates

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1325000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2740000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1979000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1325000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.30.14-gke.1059000
 - 1.31.12-gke.1110000
 - 1.32.6-gke.1025000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R41) Version updates

- Version [1.34.0-gke.2201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1325000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.1-gke.1127000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
- The following versions are no longer available in the Rapid channel:
 - 1.31.12-gke.1110000
 - 1.32.8-gke.1170000
 - 1.34.0-gke.1662000
 - 1.34.0-gke.2011000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.34 to version [1.34.0-gke.2201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) with this release.

#### (2025-R41) Version updates

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1130000
 - 1.31.12-gke.1110000
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R41) Version updates

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1059000
 - 1.32.6-gke.1060000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R41) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- Version [1.34.0-gke.2201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1325000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.1-gke.1127000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1341)
- The following versions are no longer available in the Rapid channel:
 - 1.31.12-gke.1110000
 - 1.32.8-gke.1170000
 - 1.34.0-gke.1662000
 - 1.34.0-gke.2011000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.34 to version [1.34.0-gke.2201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) with this release.

### Regular channel

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1130000
 - 1.31.12-gke.1110000
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Stable channel

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1059000
 - 1.32.6-gke.1060000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Extended channel

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2740000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1979000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2610000
 - 1.28.15-gke.2730000
 - 1.29.15-gke.1835000
 - 1.29.15-gke.1971000
 - 1.30.14-gke.1130000
 - 1.31.12-gke.1110000
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### No channel

- Version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1325000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2740000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1979000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1325000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.13-gke.1008000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13113)
 - [1.32.9-gke.1092000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.30.14-gke.1059000
 - 1.31.12-gke.1110000
 - 1.32.6-gke.1025000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

**Guest Environment**

Version `20250930.01` of the guest agent, which introduces the plugin-based
architecture to Debian 11, is now available.

For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

**Looker**

The `sql_preamble` parameter now [supports Liquid statements](https://cloud.google.com/looker/docs/reference/param-explore-sql-preamble#using_liquid_in_sql_preamble). This update is supported on Looker 25.12 and later versions.

**Looker Studio**

**Double-click to resize chart margins**

You can now double-click the chart boundaries of a time, a bar, a line, an area, or a scatter chart to reset the boundaries to their default settings.

**More data from Google Ads**

You can visualize the following fields using the the [Google Ads connector](https://cloud.google.com/looker/docs/studio/connect-to-google-ads):

- Conversions (by conv. date)
- Conv. value (by conv. date)
- All conv. (by conv. date)
- All conv. value (by conv. date)
- New vs. returning customers
- Gross profit
- Gross profit margin

**Sensitive Data Protection**

This is an addition to the May 1 release note announcing the deprecation of the
ability to send inspection and discovery results from Sensitive Data Protection
to Data Catalog.

If you have workflows that create inspection jobs or job triggers and set the
deprecated
[`PublishFindingsToCloudDataCatalog`](https://cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/Action#publishfindingstoclouddatacatalog)
action, you must update those workflows by January 30, 2026. On or after this
date, new jobs and job triggers that are created by those workflows will fail.

**Spanner**

You can now use repeatable read isolation (in [Preview](https://cloud.google.com/products#product-launch-stages0)) to reduce latency and transaction abort rates for workloads that have many reads contending with fewer writes. For more information, see [Repeatable read isolation](https://cloud.google.com/spanner/docs/isolation-levels#repeatable-read).

**Vertex AI Search**

**Vertex AI Search: Renamed from AI Applications**

The AI Applications product has been renamed as Vertex AI Search in the following contexts:

- The documentation set. See [What is Vertex AI Search?](https://cloud.google.com/generative-ai-app-builder/docs/introduction)
- The marketing collateral. See [Vertex AI Search](https://cloud.google.com/enterprise-search).

What has not changed:

- The user interface in the Google Cloud console is still referred to as AI Applications. See [AI Applications](https://console.cloud.google.com/gen-app-builder).
- The APIs still use the DiscoveryEngine API endpoints. See [APIs and reference](https://cloud.google.com/generative-ai-app-builder/docs/apis).

Despite the rebrand, the product functionality remains the same.

## October 01, 2025

**Access Approval**

Certificate Manager is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Access Transparency**

Certificate Manager is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Agent Assist**

[Smart compose](https://cloud.google.com/agent-assist/priv/docs/smart-compose) is no longer in use and will be permanently removed in October 2025. Refer to [Generative smart reply](https://cloud.google.com/agent-assist/priv/docs/generative-smart-reply) for an alternative.

**BigQuery**

You can now apply
[SQL query generated in the Gemini Cloud Assist chat](https://docs.cloud.google.com/bigquery/docs/write-sql-gemini#chat)
to the query open in your editor. This feature is in
[Preview](https://cloud.google.com/products/#product-launch-stages).

**Carbon Footprint**

Cloud Carbon Footprint launched an improved data export experience in the Cloud Carbon console, now available in Experimental Preview.

When you click **Data export** on the Cloud Carbon console Ul for a given billing account, you can now see Carbon Footprint exports that you have access to for that billing account, in addition to the ability to create a new data export. This feature helps you better manage your Carbon Footprint exports in BigQuery. [Read more](https://cloud.google.com/carbon-footprint/docs/export#manage) for details.

In some cases, the list of exports may not be complete for the following reasons:

- **Permissions**: The export was configured in a project that you don't have permission to view.
- **Performance Optimization**: To optimize performance and prevent latency when you have access to a very large number of projects, the search may not display exports in all projects.

**Cloud Run functions**

Cloud Run functions now provides an [upgrade tool](https://cloud.google.com/functions/1stgendocs/migrating/upgrade-gen1-functions) for upgrading 1st gen functions to Cloud Run. This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Google Cloud Managed Service for Apache Kafka**

Support for Kafka Connect is now [generally available](https://cloud.google.com/products#product-launch-stages) (GA). Kafka Connect lets you stream data at scale between Managed Service for Apache Kafka clusters and other systems, such as external Kafka deployments, BigQuery, Cloud Storage, or Pub/Sub. For more information, see [Kafka Connect overview](https://docs.cloud.google.com/managed-service-for-apache-kafka/docs/kafka-connect-overview).

**Google Kubernetes Engine**

The GKE cluster autoscaler now allows for a significantly longer node drain time. From GKE version 1.32.7-gke.1079000 and later, the graceful node drain timeout has been increased from 10 minutes to 1 hour. For more information, see [How cluster autoscaler works](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-autoscaler#how_cluster_autoscaler_works).

The [`InPlaceOrRecreate`](https://cloud.google.com/kubernetes-engine/docs/concepts/verticalpodautoscaler#inplaceorrecreate_mode) mode for Vertical Pod Autoscaler (VPA) is now available for Public Preview in GKE.

This mode uses [In-Place Pod Resize (IPPR/IPPU)](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler/enhancements/4016-in-place-updates-support), which allows VPA to automatically adjust workload resources, without requiring Pod recreation. This seamless rightsizing capability helps ensure better service continuity and helps minimize costs by optimizing resource allocation, particularly during idle periods.

VPA is enabled by default in Autopilot clusters. For Standard clusters, you must first enable VPA. For more information on configuring a VPA object, see
[Set Pod resource requests automatically](https://cloud.google.com/kubernetes-engine/docs/how-to/vertical-pod-autoscaling#gcloud).

**NetApp Volumes**

The manual QoS feature is now generally available for Google Cloud NetApp Volumes, supporting the Standard, Premium, and Extreme service levels. For more information, see [Manual QoS](https://cloud.google.com/netapp/volumes/docs/performance/optimize-performance#manual_qos).

**Oracle Database@Google Cloud**

Oracle Database@Google Cloud supports [customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/oracle/database/docs/cmek) using Cloud Key Management Service. You can [enable CMEK on Exadata VM Clusters and Autonomous Databases](https://docs.cloud.google.com/oracle/database/docs/use-cmek). This feature is [generally available (GA)](https://cloud.google.com/products#product-launch-stages).

**Spanner**

The [Spanner CLI](https://cloud.google.com/spanner/docs/spanner-cli) is generally available. Bundled with gcloud, you can use the Spanner command-line interface to open an interactive session or automate SQL executions from the shell or an input file.

**Vertex AI Workbench**

[Generally available (GA)](https://cloud.google.com/products/#product-launch-stages):
You can use [Workforce Identity Federation](https://docs.cloud.google.com/iam/docs/workforce-identity-federation)
with Vertex AI Workbench instances. Workforce Identity Federation lets
you create and manage Vertex AI Workbench instances with credentials
provided by an external identity provider (IdP). For more information, see
[Create an instance with third party credentials](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-third-party-instance).

## September 30, 2025

**AlloyDB for PostgreSQL**

You can enable [`alloydb.enable_cache_aware_costing`](https://cloud.google.com/alloydb/docs/reference/alloydb-flags#alloydb.enable_cache_aware_costing) to turn on
cache awareness for AlloyDB for PostgreSQL's query planner. This improves index
scan query plans for query performance and reduces IO costs. This feature
is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud Composer**

The `GCE_METADATA_TIMEOUT` environment variable is changed to reserved. This
change addresses an issue where setting a low timeout value disrupted the
environment's operations that relied on the metadata server.

DAG UI now correctly generates error messages about malformed serialized DAG.

_(Airflow 2.10.5)_ The `apache-airflow-providers-google` package was upgraded
to version 17.2.0 in Cloud Composer 2 images and Cloud Composer 3 builds.

For more information about changes, see the
[apache-airflow-providers-google changelog](https://airflow.apache.org/docs/apache-airflow-providers-google/stable/changelog.html) from version 17.1.0 to
version 17.2.0.

_(Airflow 2.10.5)_ CloudComposerDAGRunSensor is broken in the
`apache-airflow-providers-google` package version 17.2.0. This package is used
by Cloud Composer versions and builds with Airflow 2.10.5 available in this
release. If your DAGs use this sensor, we recommend you postpone upgrading
until the issue is resolved.

_(Airflow 2.10.5)_ The `apache-airflow-providers-cncf-kubernetes` package was
[upgraded to version 10.8.0](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/changelog.html)
from version 10.7.0. For changes in other packages, see the
[preinstalled packages changelog](https://cloud.google.com/composer/docs/versions-packages).

New [Airflow builds](https://cloud.google.com/composer/docs/composer-versions#images-composer-3)
are available in Cloud Composer 3:

- [composer-3-airflow-2.10.5-build.15](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-10-5-build-15) (default)
- [composer-3-airflow-2.9.3-build.35](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-9-3-build-35)

New [images](https://cloud.google.com/composer/docs/composer-versions#images-composer-2)
are available in Cloud Composer 2:

- [composer-2.14.4-airflow-2.10.5](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-4-airflow-2-10-5) (default)
- [composer-2.14.4-airflow-2.9.3](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-4-airflow-2-9-3)

The following Cloud Composer versions and builds have reached their
[end of support period](https://cloud.google.com/composer/docs/composer-versioning-overview#version-deprecation-and-support):
composer-2.9.4-\*, composer-3-airflow-2.9.1 builds from build.0 to build.7, and
composer-3-airflow-2.7.3-build.16.

**Cloud DNS**

[Alias records](https://cloud.google.com/dns/docs/records-overview#alias-records) are available in [GA](https://cloud.google.com/products#product-launch-stages).

This custom record type provides CNAME-like functionality at the zone apex, mapping the apex domain name to a canonical target.

**Cloud Service Mesh**

You can now configure traffic routing using [Cloud Service Mesh service routing APIs](https://cloud.google.com/service-mesh/docs/configure-cloud-service-mesh-for-cloud-run#service_to_service) between Cloud Run and Cloud Run, Google Kubernetes Engine, and Google Compute Engine services. (GA).

Managed Cloud Service Mesh with a TD control plane in the Rapid release channel will start using proxy images with an [internal envoy version](https://cloud.google.com/service-mesh/docs/supported-features-managed#base_images).

All features supported by Managed (TD) control planes are supported by this proxy. To identify which proxy version is used in a cluster, see [Identify the proxy versions used in the cluster](https://cloud.google.com/service-mesh/docs/troubleshooting/troubleshoot-proxy#identify_the_proxy_version_used_in_the_cluster).

This release uses the version `csm_istio_proxy_20250611.00_p0`. More details about the proxy version can be found on the [Versions](https://cloud.google.com/service-mesh/versions) page.

**Cloud Storage**

[Object contexts](https://cloud.google.com/storage/docs/object-contexts) are now available in [Preview](https://cloud.google.com/products#product-launch-stages). Object contexts let you attach contextual
information to your objects to help you manage and discover data.

**Cloud VPN**

Cloud VPN supports customizable cipher options for your VPN tunnels. You can configure ciphers as per your security requirements. This feature is **Generally Available**.

For more information, see [Configure ciphers in Cloud VPN tunnel](https://cloud.google.com/network-connectivity/docs/vpn/concepts/overview#configure-ciphers).

**Compute Engine**

Version `20250930.01` includes the following fixes for issues found in the
plugin-based architecture. For more information about the plugin-based
architecture, see [Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

- Fixes an issue where the networking module incorrectly added routes when
`ip_forwarding` and `target_instance_ips` settings were disabled in `/etc/default/instance_configs.cfg`.
- Prevents unnecessary error logs in the OS Login module caused by attempts to
read a non-existent file.

**Datastream**

Datastream support for Salesforce as a source is now [generally available (GA)](https://cloud.google.com/products/#product-launch-stages). For more information, see [the documentation](https://cloud.google.com/datastream/docs/sources-salesforce).

**Generative AI on Vertex AI**

[DeepSeek-V3.2-Exp](https://console.cloud.google.com/vertex-ai/publishers/deepseek-ai/model-garden/deepseek-v3-2) is available through Model Garden.

**Google SecOps**

**Customize Events table columns in Search**

You can now specify which columns appear in the **Events** table on the
**Search** page and in **tables** within your **dashboard widgets**. Use the `select`
and `unselect` keywords to define the displayed columns.

For more information, see [Control columns using select and unselect keywords](https://docs.cloud.google.com/chronicle/docs/investigation/select-unselect).

**Google SecOps SIEM**

**Customize Events table columns in Search**

You can now specify which columns appear in the **Events** table on the
**Search** page and in **tables** within your **dashboard widgets**. Use the `select`
and `unselect` keywords to define the displayed columns.

For more information, see [Control columns using select and unselect keywords](https://docs.cloud.google.com/chronicle/docs/investigation/select-unselect).

**Customize Events table columns in Search**

You can now specify which columns appear in the **Events** table on the
**Search** page and in **tables** within your **dashboard widgets**. Use the `select`
and `unselect` keywords to define the displayed columns.

For more information, see [Control columns using select and unselect keywords](https://docs.cloud.google.com/chronicle/docs/investigation/select-unselect).

**Guest Environment**

Version `20250930.01` includes the following fixes for issues found in the
plugin-based architecture. For more information about the plugin-based
architecture, see [Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

- Fixes an issue where the networking module incorrectly added routes when
`ip_forwarding` and `target_instance_ips` settings were disabled in `/etc/default/instance_configs.cfg`.
- Prevents unnecessary error logs in the OS Login module caused by attempts to
read a non-existent file.

**Looker**

The following features are coming soon for use with Conversational Analytics:

- New model-specific Looker permissions are available to [manage](https://cloud.google.com/looker/docs/admin-panel-users-roles#gemini_ca_agent_manager) and [use](https://cloud.google.com/looker/docs/admin-panel-users-roles#gemini_ca_agent_user) the [Conversational Analytics data agents](https://cloud.google.com/looker/docs/studio/conversational-data-agents-looker) that are created to chat with Looker Explores. You can grant these to users as part of a custom role, or use one of two new default roles, [Conversational Analytics Agent Manager](https://cloud.google.com/looker/docs/admin-panel-users-roles#conversational_analytics_agent_manager) and [Conversational Analytics User](https://cloud.google.com/looker/docs/admin-panel-users-roles#conversational_analytics_user), to manage and use agents, respectively.

- You can now select up to five Looker Explores as data sources for a data agent.

- You can now [share data agents](https://cloud.google.com/looker/docs/studio/conversational-data-agents-looker#share-data-agents) to let other users chat with your agent and its Explores.


**Memorystore for Redis Cluster**

The [customer-managed encryption keys (CMEK)](https://cloud.google.com/memorystore/docs/cluster/about-cmek) feature for Memorystore for Redis Cluster is now [Generally Available](https://cloud.google.com/products#product-launch-stages).

**Network Intelligence Center**

The following insight types and subtypes are no longer supported in [Network Analyzer](https://cloud.google.com/network-intelligence-center/docs/network-analyzer/overview):

- Recommender insight type and subtypes:
 - `google.networkanalyzer.managedservices.cloudSqlInsight`, including `BLOCKED_BY_EGRESS_FIREWALL`, `BLOCKED_BY_ROUTING_ISSUE`, and `INSTANCE_NOT_RUNNING`
 - `CONTROL_PLANE_TO_NODE_BLOCKED_BY_INGRESS_FIREWALL`
 - `CONTROL_PLANE_TO_NODE_BLOCKED_BY_ROUTING_ISSUE`
 - `EXTERNAL_IP_UNASSIGNED`
 - `MISSING_ROUTES_TO_GOOGLE_APIS_AND_SERVICES`
 - `PRIVATE_GOOGLE_ACCESS_DISABLED`
- Cloud Logging insight types:
 - `CLOUD_SQL_PRIVATE_IP_BLOCKED_BY_EGRESS_FIREWALL`
 - `CLOUD_SQL_PRIVATE_IP_BLOCKED_BY_ROUTING_ISSUE`
 - `CLOUD_SQL_PRIVATE_IP_INSTANCE_NOT_RUNNING`
 - `GKE_CONTROL_PLANE_TO_NODE_BLOCKED_BY_INGRESS_FIREWALL_ON_NODE`
 - `GKE_CONTROL_PLANE_TO_NODE_BLOCKED_BY_ROUTING_ISSUE`

**Spanner**

A monthly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [spanner/admin/database/apiv1](https://github.com/googleapis/google-cloud-go/tree/main/spanner/admin/database/apiv1)

#### [1.85.0](https://github.com/googleapis/google-cloud-go/compare/spanner/v1.84.1...spanner/v1.85.0) (2025-08-28)

##### Features

- **spanner:** Enable multiplex sessions by default for all operations ( [#12734](https://github.com/googleapis/google-cloud-go/issues/12734)) ( [0491ba6](https://github.com/googleapis/google-cloud-go/commit/0491ba6f258600cc518a5a2c274caa0fb6105c8a))

##### Performance Improvements

- **spanner:** Improve mutationProto allocations and performance ( [#12740](https://github.com/googleapis/google-cloud-go/issues/12740)) ( [2a4add5](https://github.com/googleapis/google-cloud-go/commit/2a4add5405205fea315b17e4f70096d4be78b506))

#### [1.85.1](https://github.com/googleapis/google-cloud-go/compare/spanner/v1.85.0...spanner/v1.85.1) (2025-09-12)

##### Bug Fixes

- **spanner:** Disable afe\_connectivity\_error\_count metric ( [#12866](https://github.com/googleapis/google-cloud-go/issues/12866)) ( [baab714](https://github.com/googleapis/google-cloud-go/commit/baab714b87311822a7c8c5202430a0cd7e11cc7d))

##### Documentation

- **spanner:** A comment for enum Kind is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum Priority is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum value LOCK\_HINT\_EXCLUSIVE in enum LockHint is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum value LOCK\_HINT\_UNSPECIFIED in enum LockHint is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum value ORDER\_BY\_PRIMARY\_KEY in enum OrderBy is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum value ORDER\_BY\_UNSPECIFIED in enum OrderBy is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum value PROFILE in enum QueryMode is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for enum value SERIALIZABLE in enum IsolationLevel is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field approximate\_last\_use\_time in message .google.spanner.v1.Session is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field auto\_failover\_disabled in message .google.spanner.v1.DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field columns in message .google.spanner.v1.Mutation is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field data\_boost\_enabled in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field data\_boost\_enabled in message .google.spanner.v1.ReadRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field exclude\_replicas in message .google.spanner.v1.DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field exclude\_txn\_from\_change\_streams in message .google.spanner.v1.BatchWriteRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field include\_replicas in message .google.spanner.v1.DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field index in message .google.spanner.v1.PlanNode is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field insert\_or\_update in message .google.spanner.v1.Mutation is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field key\_set in message .google.spanner.v1.Mutation is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field key\_set in message .google.spanner.v1.PartitionReadRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field key\_set in message .google.spanner.v1.ReadRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field kind in message .google.spanner.v1.PlanNode is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field last\_statement in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field last\_statements in message .google.spanner.v1.ExecuteBatchDmlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field limit in message .google.spanner.v1.ReadRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field location in message .google.spanner.v1.DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field max\_commit\_delay in message .google.spanner.v1.CommitRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field max\_partitions in message .google.spanner.v1.PartitionOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field multiplexed in message .google.spanner.v1.Session is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field mutation\_key in message .google.spanner.v1.BeginTransactionRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field optimizer\_statistics\_package in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field optimizer\_version in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field order\_by in message .google.spanner.v1.ReadRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field param\_types in message .google.spanner.v1.ExecuteBatchDmlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field param\_types in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field param\_types in message .google.spanner.v1.PartitionQueryRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field params in message .google.spanner.v1.ExecuteBatchDmlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field params in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field params in message .google.spanner.v1.PartitionQueryRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field partition\_size\_bytes in message .google.spanner.v1.PartitionOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field partition\_token in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field partition\_token in message .google.spanner.v1.Partition is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field partition\_token in message .google.spanner.v1.ReadRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field plan\_nodes in message .google.spanner.v1.QueryPlan is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field precommit\_token in message .google.spanner.v1.CommitRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field precommit\_token in message .google.spanner.v1.ExecuteBatchDmlResponse is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field ranges in message .google.spanner.v1.KeySet is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field replace in message .google.spanner.v1.Mutation is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field request\_options in message .google.spanner.v1.BeginTransactionRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field request\_tag in message .google.spanner.v1.RequestOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field return\_commit\_stats in message .google.spanner.v1.CommitRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field seqno in message .google.spanner.v1.ExecuteBatchDmlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field seqno in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field session\_count in message .google.spanner.v1.BatchCreateSessionsRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field session\_template in message .google.spanner.v1.BatchCreateSessionsRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field short\_representation in message .google.spanner.v1.PlanNode is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field single\_use\_transaction in message .google.spanner.v1.CommitRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field sql in message .google.spanner.v1.PartitionQueryRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field transaction in message .google.spanner.v1.ExecuteSqlRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field transaction in message .google.spanner.v1.PartitionQueryRequest is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field transaction\_tag in message .google.spanner.v1.RequestOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field values in message .google.spanner.v1.Mutation is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for field variable in message .google.spanner.v1.PlanNode is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for message DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for message DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for message DirectedReadOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for message Mutation is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for message PartitionOptions is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for message PlanNode is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method BatchWrite in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method Commit in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method CreateSession in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method DeleteSession in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method ExecuteSql in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method ExecuteStreamingSql in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method GetSession in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method PartitionQuery in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method PartitionRead in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method Read in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))
- **spanner:** A comment for method Rollback in service Spanner is changed ( [51583bd](https://github.com/googleapis/google-cloud-go/commit/51583bd5c9b886d22b45da092dc8311422b8b5ac))

### Java

### Changes for [google-cloud-spanner](https://github.com/googleapis/java-spanner)

#### [6.99.0](https://github.com/googleapis/java-spanner/compare/v6.98.1...v6.99.0) (2025-08-26)

##### Features

- Support read lock mode for R/W transactions ( [#4010](https://github.com/googleapis/java-spanner/issues/4010)) ( [7d752d6](https://github.com/googleapis/java-spanner/commit/7d752d686e638b6266aab3a5188c01641d2f9adc))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.0 ( [52c68db](https://github.com/googleapis/java-spanner/commit/52c68db5c75f24a066c2e828ed79917c824f699b))
- GetCommitResponse() should return error if tx has not committed ( [#4021](https://github.com/googleapis/java-spanner/issues/4021)) ( [a2c179f](https://github.com/googleapis/java-spanner/commit/a2c179f2e7c19d295bdbf9cf1bbd1c5562dd9e21))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.0 ( [#4024](https://github.com/googleapis/java-spanner/issues/4024)) ( [7e3294f](https://github.com/googleapis/java-spanner/commit/7e3294f6d42bddb4cfff67334118f615c90c3bb7))

#### [6.100.0](https://github.com/googleapis/java-spanner/compare/v6.99.0...v6.100.0) (2025-09-11)

##### Features

- Read\_lock\_mode support for connections ( [#4031](https://github.com/googleapis/java-spanner/issues/4031)) ( [261abb4](https://github.com/googleapis/java-spanner/commit/261abb4b9c5ff00fac2d816a31926b23264657c4))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.1 ( [e9773a7](https://github.com/googleapis/java-spanner/commit/e9773a7aa27a414d56093b4e09e0f197a07b5980))
- Disable afe\_connectivity\_error\_count metric ( [#4041](https://github.com/googleapis/java-spanner/issues/4041)) ( [f89c1c0](https://github.com/googleapis/java-spanner/commit/f89c1c0517ba6b895f405b0085b8df41aac952be))
- Skip session delete in case of multiplexed sessions ( [#4029](https://github.com/googleapis/java-spanner/issues/4029)) ( [8bcb09d](https://github.com/googleapis/java-spanner/commit/8bcb09d141fe986c92ccacbaa9a45302c5c8e79d))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#4034](https://github.com/googleapis/java-spanner/issues/4034)) ( [13bfa7c](https://github.com/googleapis/java-spanner/commit/13bfa7c68c7ea887e679fb5504dceb85cbb43cb9))

##### Documentation

- A comment for field `ranges` in message `.google.spanner.v1.KeySet` is changed ( [e9773a7](https://github.com/googleapis/java-spanner/commit/e9773a7aa27a414d56093b4e09e0f197a07b5980))

#### [6.101.1](https://github.com/googleapis/java-spanner/compare/v6.101.0...v6.101.1) (2025-09-26)

##### Bug Fixes

- Potential NullPointerException in LocalConnectionChecker ( [#4092](https://github.com/googleapis/java-spanner/issues/4092)) ( [3b9f597](https://github.com/googleapis/java-spanner/commit/3b9f597ba60199a16556824568b24908ce938a69))

#### [6.101.0](https://github.com/googleapis/java-spanner/compare/v6.100.0...v6.101.0) (2025-09-26)

##### Features

- Add transaction\_timeout connection property ( [#4056](https://github.com/googleapis/java-spanner/issues/4056)) ( [cdc52d4](https://github.com/googleapis/java-spanner/commit/cdc52d49b39c57e7255f4e09fb33a41f4810397d))
- TPC support ( [#4055](https://github.com/googleapis/java-spanner/issues/4055)) ( [7625cce](https://github.com/googleapis/java-spanner/commit/7625cce9ad48b14a1cff9c2ede86a066ea292bef))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.2 ( [8d6cbf6](https://github.com/googleapis/java-spanner/commit/8d6cbf6bea9cbd823b8f0070516e34b4d8428e87))
- Potential NullPointerException in Value#hashCode ( [#4046](https://github.com/googleapis/java-spanner/issues/4046)) ( [74abb34](https://github.com/googleapis/java-spanner/commit/74abb341e2ea42bbf0a2de4ec3e3555335b5fd9f))
- Recalculate remaining statement timeout after retry ( [#4053](https://github.com/googleapis/java-spanner/issues/4053)) ( [5e26596](https://github.com/googleapis/java-spanner/commit/5e26596f4f9c924260da0908920854d8ddfc626b))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.2 ( [#4057](https://github.com/googleapis/java-spanner/issues/4057)) ( [d782aff](https://github.com/googleapis/java-spanner/commit/d782aff63ff81e1b760690d4dee3e566028d522e))

### Node.js

### Changes for [@google-cloud/spanner](https://github.com/googleapis/nodejs-spanner)

#### [8.2.0](https://github.com/googleapis/nodejs-spanner/compare/v8.1.0...v8.2.0) (2025-08-26)

##### Features

- **spanner:** Add support for multiplexed session for r/w transactions ( [#2351](https://github.com/googleapis/nodejs-spanner/issues/2351)) ( [6a9f1a2](https://github.com/googleapis/nodejs-spanner/commit/6a9f1a2b2c0dad955593571c71e9d4b6c9e7eeee))
- **spanner:** Support setting read lock mode ( [#2388](https://github.com/googleapis/nodejs-spanner/issues/2388)) ( [bd66f61](https://github.com/googleapis/nodejs-spanner/commit/bd66f61f3ecac65678d31cbc841c11cd0fb7c3da))

##### Bug Fixes

- **deps:** Add uuid to dependencies ( [#2376](https://github.com/googleapis/nodejs-spanner/issues/2376)) ( [0b2060b](https://github.com/googleapis/nodejs-spanner/commit/0b2060b4ad7302ab23ac757e79fe760e34e81083))
- **deps:** Update dependency @grpc/proto-loader to ^0.8.0 ( [#2354](https://github.com/googleapis/nodejs-spanner/issues/2354)) ( [75dc4da](https://github.com/googleapis/nodejs-spanner/commit/75dc4daf114cbc4eb4669ed6cb042af051cdce63))
- **deps:** Update dependency google-gax to v5.0.1 ( [#2362](https://github.com/googleapis/nodejs-spanner/issues/2362)) ( [9223470](https://github.com/googleapis/nodejs-spanner/commit/922347014ac3966ec4a48116b61ba4850edf0b50))
- Provide option to disable built in metrics ( [#2380](https://github.com/googleapis/nodejs-spanner/issues/2380)) ( [b378e2e](https://github.com/googleapis/nodejs-spanner/commit/b378e2ed6739acf76f3f3f27090311129dd83473))
- Race condition among transactions when running parallely ( [#2369](https://github.com/googleapis/nodejs-spanner/issues/2369)) ( [f8b6f63](https://github.com/googleapis/nodejs-spanner/commit/f8b6f6340f4f04e04213fdf0a9665d643f474eeb))

#### [8.2.1](https://github.com/googleapis/nodejs-spanner/compare/v8.2.0...v8.2.1) (2025-09-12)

##### Bug Fixes

- **deps:** Update dependency google-gax to v5.0.3 ( [#2371](https://github.com/googleapis/nodejs-spanner/issues/2371)) ( [8a175e2](https://github.com/googleapis/nodejs-spanner/commit/8a175e2e5cc8d0ed81faee7b24b59b5026758a59))
- Disable afe\_connectivity\_error\_count metric ( [af72d70](https://github.com/googleapis/nodejs-spanner/commit/af72d707c8857d5596bd2b93830e52c8e152967f))

**Text-to-Speech**

Gemini-TTS is [generally available (GA)](https://cloud.google.com/products?e=48754805#product-launch-stages) and provides support for 30 voices and over 70 locales. You can synthesize single or multi-speaker speech from short snippets to long-form narratives. You can precisely dictate style, accent, pace, tone, and even emotional expression using natural-language prompts.

For more information, see [Gemini TTS](https://cloud.google.com/text-to-speech/docs/gemini-tts). Give it a try in [Media Studio](https://console.cloud.google.com/vertex-ai/studio/media/generate;tab=audio).

**Vertex AI**

[DeepSeek-V3.2-Exp](https://console.cloud.google.com/vertex-ai/publishers/deepseek-ai/model-garden/deepseek-v3-2) is available through Model Garden.

## September 29, 2025

**AlloyDB for PostgreSQL**

The `alloydb_scann` extension version `0.1.3` is updated to include the following vector search improvements in ( [Preview](https://cloud.google.com/products#product-launch-stages)):

- You can now [automatically create ScaNN indexes](https://docs.cloud.google.com/alloydb/docs/ai/create-scann-index) that are optimized for search performance or for a balance between index build times and search performance with the auto index feature.
- AlloyDB AI's [adaptive filtering](https://docs.cloud.google.com/alloydb/docs/ai/adaptive-filtering) for filtered vector searches now dynamically switches between pre-filtering and inline filtering. This enhancement further optimizes query performance by allowing the query optimizer to dynamically choose the most efficient filtering strategy. For more information, see [Activate adaptive filtering in AlloyDB AI](https://docs.cloud.google.com/alloydb/docs/ai/activate-adaptive-filtering).
- AlloyDB AI now [integrates ScaNN indexes with the columnar engine](https://docs.cloud.google.com/alloydb/docs/columnar-engine/configure#configure-index-cache). You can now accelerate your vector similarity search by [loading ScaNN indexes into the columnar engine](https://docs.cloud.google.com/alloydb/docs/columnar-engine/manage-content-manually#manage-index-cache).
- The `alloydb_scann` extension now provides a satisfy limit feature that improves query recall for vector searches. If a search returns fewer results than specified in the `LIMIT` clause, the scan continues until the `LIMIT` is met or a configured upper bound is reached. To enable this feature, set the [`scann.satisfy_limit`](https://docs.cloud.google.com/alloydb/docs/reference/ai/scann-index-reference#scann-satisfy-limit) flag to `relaxed order`. You can also use the [`scann.max_pct_leaves_to_search`](https://docs.cloud.google.com/alloydb/docs/reference/ai/scann-index-reference#scann-max-pct-leaves-to-search) flag to configure the upper bound for the search.
- You can enable vector search index recommendations for Scalable Nearest Neighbors (ScaNN) indexes using the AlloyDB index advisor. For more information, see [Use the AlloyDB index advisor with query insights](https://docs.cloud.google.com/alloydb/docs/use-index-advisor-with-query-insights#enable-extensions) or [View the index advisor's index recommendations](https://docs.cloud.google.com/alloydb/docs/use-index-advisor#view-recommendations).
- You can configure automatic index maintenance using the following flags:

 - [`scann.max_background_workers`](https://docs.cloud.google.com/alloydb/docs/reference/alloydb-flags#scann.max_background_workers) flag to control the number of background workers and increase throughput across multiple indexes.
 - [`scann.maintenance_background_naptime_s`](https://docs.cloud.google.com/alloydb/docs/reference/alloydb-flags#scann.maintenance_background_naptime_s) flag to control the minimum delay between maintenance runs.

**Apigee hybrid**

### hybrid v1.14.3

On September 29, 2025 we released an updated version of the Apigee hybrid software, 1.14.3.

- For information on upgrading, see [Upgrading Apigee hybrid to version 1.14](https://docs.cloud.google.com/apigee/docs/hybrid/v1.14/upgrade).
- For information on new installations, see [The big picture](https://docs.cloud.google.com/apigee/docs/hybrid/v1.14/big-picture).

| Bug ID | Description |
| --- | --- |
| **423597917** | **Post of an [`AppGroupAppKey`](https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.appgroups.apps.keys/updateAppGroupAppKey) scopes should result in insert operation instead of update.** |
| **420675540** | **Fixed Cassandra based replication for runtime contracts in synchronizer.** |
| **416634326** | **Presence of istio.io Custom Resource Definitions (CRDs) in an Apigee hybrid cluster could cause failure in apigee-ingressgateway-manager pods.** |
| **414499328** | **`ApigeeTelemetry` could become stuck in `creating` state** |
| **412740465** | **Fixed issue where zipkin headers were not generated by Apigee Ingress Gateway.** |
| **409048431** | **Fixes a vulnerability which could allow a SAML signature verification to be bypassed.** |
| **395272878** | **Separate Forward proxy support for `googleapis.com` and `non-googleapis.com` runtime traffic.** |
| **378686709** | **The use of wildcards (\*) in Apigee proxy basepaths would conflict with other explicit basepaths, resulting in a 404 error.** To apply this fix, follow the procedure in [Known issue 378686709](https://docs.cloud.google.com/apigee/docs/release/known-issues#378686709). |
| **367815792** | **Two new Flow Variables: `app_group_app` and `app_group_name` have been added to VerifyApiKey and Access Token policy.** |

| Bug ID | Description |
| --- | --- |
| **433952146** | **Security fix.** This addresses the following vulnerability: - [CVE-2024-6763](https://nvd.nist.gov/vuln/detail/CVE-2024-6763) |
| **433951774** | **Security fix.** This addresses the following vulnerability: - [CVE-2024-7254](https://nvd.nist.gov/vuln/detail/CVE-2024-7254) |
| **433950558** | **Security fix.** This addresses the following vulnerability: - [CVE-2024-47554](https://nvd.nist.gov/vuln/detail/CVE-2024-47554) |
| **433950370** | **Security fix.** This addresses the following vulnerability: - [CVE-2025-25193](https://nvd.nist.gov/vuln/detail/CVE-2025-25193) |
| **N/A** | **Security fixes for `apigee-asm-ingress`.** This addresses the following vulnerability: - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) |
| **N/A** | **Security fixes for `apigee-asm-istiod`.** This addresses the following vulnerability: - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) |
| **N/A** | **Security fixes for `apigee-envoy`.** This addresses the following vulnerability: - [CVE-2025-0395](https://nvd.nist.gov/vuln/detail/CVE-2025-0395) |
| **N/A** | **Security fixes for `apigee-fluent-bit`.** This addresses the following vulnerabilities: - [CVE-2025-32990](https://nvd.nist.gov/vuln/detail/CVE-2025-32990) - [CVE-2025-32988](https://nvd.nist.gov/vuln/detail/CVE-2025-32988) |
| **N/A** | **Security fixes for `apigee-hybrid-cassandra`.** This addresses the following vulnerabilities: - [CVE-2025-23015](https://nvd.nist.gov/vuln/detail/CVE-2025-23015) - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) - [CVE-2025-24970](https://nvd.nist.gov/vuln/detail/CVE-2025-24970) |
| **N/A** | **Security fixes for `apigee-hybrid-cassandra-client`.** This addresses the following vulnerability: - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) |
| **N/A** | **Security fixes for `apigee-kube-rbac-proxy`.** This addresses the following vulnerability: - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) |
| **N/A** | **Security fixes for `apigee-mart-server`.** This addresses the following vulnerabilities: - [CVE-2025-48924](https://nvd.nist.gov/vuln/detail/2025-48924) - [CVE-2025-48795](https://nvd.nist.gov/vuln/detail/2025-48795) - [CVE-2025-48734](https://nvd.nist.gov/vuln/detail/2025-48734) - [CVE-2025-24970](https://nvd.nist.gov/vuln/detail/2025-24970) - [CVE-2024-47554](https://nvd.nist.gov/vuln/detail/2024-47554) - [CVE-2024-47535](https://nvd.nist.gov/vuln/detail/2024-47535) - [CVE-2024-13009](https://nvd.nist.gov/vuln/detail/2024-13009) - [CVE-2024-8184](https://nvd.nist.gov/vuln/detail/2024-8184) - [CVE-2024-7254](https://nvd.nist.gov/vuln/detail/2024-7254) - [CVE-2024-6763](https://nvd.nist.gov/vuln/detail/2024-6763) |
| **N/A** | **Security fixes for `apigee-operators`.** This addresses the following vulnerability: - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) |
| **N/A** | **Security fixes for `apigee-stackdriver-logging-agent`.** This addresses the following vulnerabilities: - [CVE-2025-43857](https://nvd.nist.gov/vuln/detail/CVE-2025-43857) - [CVE-2024-41946](https://nvd.nist.gov/vuln/detail/CVE-2024-41946) - [CVE-2024-41123](https://nvd.nist.gov/vuln/detail/CVE-2024-41123) - [CVE-2024-25062](https://nvd.nist.gov/vuln/detail/CVE-2024-25062) - [CVE-2023-42915](https://nvd.nist.gov/vuln/detail/CVE-2023-42915) - [CVE-2023-33953](https://nvd.nist.gov/vuln/detail/CVE-2023-33953) - [CVE-2022-34169](https://nvd.nist.gov/vuln/detail/CVE-2022-34169) - [CVE-2022-32511](https://nvd.nist.gov/vuln/detail/CVE-2022-32511) - [CVE-2022-32207](https://nvd.nist.gov/vuln/detail/CVE-2022-32207) - [CVE-2022-29181](https://nvd.nist.gov/vuln/detail/CVE-2022-29181) - [CVE-2022-28739](https://nvd.nist.gov/vuln/detail/CVE-2022-28739) - [CVE-2022-27782](https://nvd.nist.gov/vuln/detail/CVE-2022-27782) - [CVE-2022-24839](https://nvd.nist.gov/vuln/detail/CVE-2022-24839) - [CVE-2022-24836](https://nvd.nist.gov/vuln/detail/CVE-2022-24836) - [CVE-2022-23308](https://nvd.nist.gov/vuln/detail/CVE-2022-23308) - [CVE-2022-0759](https://nvd.nist.gov/vuln/detail/CVE-2022-0759) - [CVE-2021-41819](https://nvd.nist.gov/vuln/detail/CVE-2021-41819) - [CVE-2021-41817](https://nvd.nist.gov/vuln/detail/CVE-2021-41817) - [CVE-2021-4044](https://nvd.nist.gov/vuln/detail/CVE-2021-4044) - [CVE-2021-3518](https://nvd.nist.gov/vuln/detail/CVE-2021-3518) - [CVE-2021-3517](https://nvd.nist.gov/vuln/detail/CVE-2021-3517) - [CVE-2021-32740](https://nvd.nist.gov/vuln/detail/CVE-2021-32740) - [CVE-2021-32066](https://nvd.nist.gov/vuln/detail/CVE-2021-32066) - [CVE-2021-31799](https://nvd.nist.gov/vuln/detail/CVE-2021-31799) - [CVE-2021-30560](https://nvd.nist.gov/vuln/detail/CVE-2021-30560) - [CVE-2021-28966](https://nvd.nist.gov/vuln/detail/CVE-2021-28966) - [CVE-2021-28965](https://nvd.nist.gov/vuln/detail/CVE-2021-28965) - [CVE-2021-23214](https://nvd.nist.gov/vuln/detail/CVE-2021-23214) - [CVE-2021-22926](https://nvd.nist.gov/vuln/detail/CVE-2021-22926) - [CVE-2020-7595](https://nvd.nist.gov/vuln/detail/CVE-2020-7595) - [CVE-2020-25695](https://nvd.nist.gov/vuln/detail/CVE-2020-25695) - [CVE-2020-25694](https://nvd.nist.gov/vuln/detail/CVE-2020-25694) - [CVE-2020-25613](https://nvd.nist.gov/vuln/detail/CVE-2020-25613) - [CVE-2019-9193](https://nvd.nist.gov/vuln/detail/CVE-2019-9193) - [CVE-2019-3881](https://nvd.nist.gov/vuln/detail/CVE-2019-3881) - [CVE-2019-20388](https://nvd.nist.gov/vuln/detail/CVE-2019-20388) - [CVE-2019-10211](https://nvd.nist.gov/vuln/detail/CVE-2019-10211) - [CVE-2019-10210](https://nvd.nist.gov/vuln/detail/CVE-2019-10210) - [CVE-2019-10128](https://nvd.nist.gov/vuln/detail/CVE-2019-10128) - [CVE-2019-10127](https://nvd.nist.gov/vuln/detail/CVE-2019-10127) - [CVE-2018-25032](https://nvd.nist.gov/vuln/detail/CVE-2018-25032) - [CVE-2018-1115](https://nvd.nist.gov/vuln/detail/CVE-2018-1115) - [CVE-2018-10915](https://nvd.nist.gov/vuln/detail/CVE-2018-10915) - [CVE-2018-1058](https://nvd.nist.gov/vuln/detail/CVE-2018-1058) - [CVE-2018-1053](https://nvd.nist.gov/vuln/detail/CVE-2018-1053) - [CVE-2017-7546](https://nvd.nist.gov/vuln/detail/CVE-2017-7546) - [CVE-2017-7486](https://nvd.nist.gov/vuln/detail/CVE-2017-7486) - [CVE-2017-7484](https://nvd.nist.gov/vuln/detail/CVE-2017-7484) - [CVE-2017-17405](https://nvd.nist.gov/vuln/detail/CVE-2017-17405) - [CVE-2017-15098](https://nvd.nist.gov/vuln/detail/CVE-2017-15098) - [CVE-2017-14798](https://nvd.nist.gov/vuln/detail/CVE-2017-14798) - [CVE-2016-7954](https://nvd.nist.gov/vuln/detail/CVE-2016-7954) - [CVE-2016-7048](https://nvd.nist.gov/vuln/detail/CVE-2016-7048) - [CVE-2016-5424](https://nvd.nist.gov/vuln/detail/CVE-2016-5424) - [CVE-2016-5423](https://nvd.nist.gov/vuln/detail/CVE-2016-5423) - [CVE-2016-0766](https://nvd.nist.gov/vuln/detail/CVE-2016-0766) - [CVE-2015-3167](https://nvd.nist.gov/vuln/detail/CVE-2015-3167) - [CVE-2015-3166](https://nvd.nist.gov/vuln/detail/CVE-2015-3166) - [CVE-2015-0244](https://nvd.nist.gov/vuln/detail/CVE-2015-0244) - [CVE-2015-0243](https://nvd.nist.gov/vuln/detail/CVE-2015-0243) - [CVE-2015-0242](https://nvd.nist.gov/vuln/detail/CVE-2015-0242) - [CVE-2015-0241](https://nvd.nist.gov/vuln/detail/CVE-2015-0241) |
| **N/A** | **Security fixes for `apigee-watcher`.** This addresses the following vulnerability: - [CVE-2025-22871](https://nvd.nist.gov/vuln/detail/CVE-2025-22871) |

**BigQuery**

To simplify access management for your Iceberg tables, you
can use [credential vending mode with the Apache Iceberg REST catalog](https://docs.cloud.google.com/bigquery/docs/blms-rest-catalog) in BigLake metastore. Credential vending removes
the need for catalog users to have direct access to Cloud Storage buckets. This
feature is in [Preview](https://cloud.google.com/products/#product-launch-stages).

You can now create BigQuery
[non-incremental materialized views over Spanner data](https://docs.cloud.google.com/bigquery/docs/materialized-views-create#spanner)
to improve query performance by periodically caching results.
This feature is in [Preview](https://cloud.google.com/products/#product-launch-stages).

BigQuery data preparation supports unnesting arrays, which expands each
array element into its own row for easier analysis. For more information, see
[Unnest arrays](https://docs.cloud.google.com/bigquery/docs/data-prep-get-suggestions#unnest-arrays).
This feature is [generally\
available](https://cloud.google.com/products#product-launch-stages) (GA).

[History-based query optimizations](https://docs.cloud.google.com/bigquery/docs/history-based-optimizations)
are now enabled by default. If history-based optimizations have been previously
disabled, you can [re-enable history-based optimizations](https://docs.cloud.google.com/bigquery/docs/history-based-optimizations#enable-history-based-optimization)
for your project or organization.

**Bigtable**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-bigtable](https://github.com/googleapis/java-bigtable)

#### [2.67.0](https://github.com/googleapis/java-bigtable/compare/v2.66.0...v2.67.0) (2025-09-24)

##### Features

- Idle channel eviction ( [#2651](https://github.com/googleapis/java-bigtable/issues/2651)) ( [70c05c9](https://github.com/googleapis/java-bigtable/commit/70c05c9c09a63c53818384d2a66c622c9b95e00e))
- Load balancing options for BigtableChannelPool ( [#2667](https://github.com/googleapis/java-bigtable/issues/2667)) ( [5adaa84](https://github.com/googleapis/java-bigtable/commit/5adaa84d80df08779da7c36a50de4632049cfe96))

##### Bug Fixes

- Add missing break; to PROTO and ENUM value type check ( [#2672](https://github.com/googleapis/java-bigtable/issues/2672)) ( [337e432](https://github.com/googleapis/java-bigtable/commit/337e4325f6cb5d11309ec5f33550d47d97cbe3c3))
- Remove beta api annotation for query paginator ( [#2660](https://github.com/googleapis/java-bigtable/issues/2660)) ( [f68a1fa](https://github.com/googleapis/java-bigtable/commit/f68a1fae49b701d1fb9942e2af2fa84a1e5b508a))

##### Dependencies

- Update shared dependencies ( [#2679](https://github.com/googleapis/java-bigtable/issues/2679)) ( [a5b8260](https://github.com/googleapis/java-bigtable/commit/a5b82609c365ae4792ed822e59039c1a046ef3ff))

**Cloud Build**

Developer Connect build triggers are now [generally available](https://cloud.google.com/products/#product-launch-stages).

You can now create build triggers that build from [repositories connected to Developer Connect](https://cloud.google.com/build/docs/triggers#devcon-triggers) using the Google Cloud Console, `gcloud`, the Cloud Build API, and Terraform.

**Cloud SQL for MySQL**

You can now [use Gemini's capabilities to fix errors in a query within Cloud SQL Studio](https://cloud.google.com/sql/docs/mysql/write-sql-gemini#fix-query) ( [Preview](https://cloud.google.com/products#product-launch-stages)).

**Cloud SQL for PostgreSQL**

You can now [use Gemini's capabilities to fix errors in a query within Cloud SQL Studio](https://cloud.google.com/sql/docs/postgres/write-sql-gemini#fix-query) ( [Preview](https://cloud.google.com/products#product-launch-stages)).

**Cloud SQL for SQL Server**

You can now [use Gemini's capabilities to fix errors in a query within Cloud SQL Studio](https://cloud.google.com/sql/docs/sqlserver/write-sql-gemini#fix-query) ( [Preview](https://cloud.google.com/products#product-launch-stages)).

**Cloud Scheduler**

VPC Service Controls support for Cloud Scheduler jobs has been extended to Google Cloud APIs that are VPC Service Controls-compliant. For more information, see [Secure cron jobs with VPC Service Controls](https://cloud.google.com/scheduler/docs/secure-with-vpcsc).

**Cloud Service Mesh**

CNI/managed data plane controller version 1.23.6-asm.15 is rolling out to all release channels.

| | | |
| --- | --- | --- |
| **CVE** | **CNI** | **MDP Controller** |
| [CVE-2025-4802](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-4802) | Yes | Yes |
| [CVE-2023-29383](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2023-29383) | Yes | Yes |
| [CVE-2024-56406](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2024-56406) | Yes | Yes |
| [CVE-2023-7008](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2023-7008) | Yes | Yes |
| [CVE-2025-1377](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-1377) | Yes | Yes |
| [CVE-2023-4039](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2023-4039) | Yes | Yes |
| [CVE-2025-46836](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-46836) | Yes | Yes |
| [CVE-2023-50495](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2023-50495) | Yes | Yes |
| [CVE-2025-4598](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-4598) | Yes | Yes |
| [CVE-2025-3576](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-3576) | Yes | Yes |
| [CVE-2025-30258](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-30258) | Yes | Yes |
| [CVE-2017-11164](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2017-11164) | Yes | Yes |
| [CVE-2022-41409](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2022-41409) | Yes | Yes |
| [CVE-2025-1372](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-1372) | Yes | Yes |
| [CVE-2022-27943](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2022-27943) | Yes | Yes |
| [CVE-2022-4899](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2022-4899) | Yes | Yes |
| [CVE-2023-34969](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2023-34969) | Yes | Yes |
| [CVE-2023-45918](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2023-45918) | Yes | Yes |

**Cloud Storage**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [storage/internal/apiv2](https://github.com/googleapis/google-cloud-go/tree/main/storage/internal/apiv2)

#### [1.57.0](https://github.com/googleapis/google-cloud-go/compare/storage/v1.56.1...storage/v1.57.0) (2025-09-23)

##### Features

- **storage/control:** Add new GetIamPolicy, SetIamPolicy, and TestIamPermissions RPCs ( [d73f912](https://github.com/googleapis/google-cloud-go/commit/d73f9123be77bb3278f48d510cd0fb22feb605bc))
- **storage:** Post support dynamic key name ( [#12677](https://github.com/googleapis/google-cloud-go/issues/12677)) ( [9e761f9](https://github.com/googleapis/google-cloud-go/commit/9e761f961a2c4351b3e0793ed655314ac5853903))
- **storage:** WithMeterProvider allows custom meter provider configuration ( [#12668](https://github.com/googleapis/google-cloud-go/issues/12668)) ( [7f574b0](https://github.com/googleapis/google-cloud-go/commit/7f574b01e0b454c1ef5c13e6a58075e394ee990d))

##### Bug Fixes

- **storage:** Free buffers in Bidi Reader ( [#12839](https://github.com/googleapis/google-cloud-go/issues/12839)) ( [bc247fd](https://github.com/googleapis/google-cloud-go/commit/bc247fdc3f5234a8bd6934e58d5b0b578f1335cb))
- **storage:** Make Writer thread-safe. ( [#12753](https://github.com/googleapis/google-cloud-go/issues/12753)) ( [9ea380b](https://github.com/googleapis/google-cloud-go/commit/9ea380bea5b980a9054d201be4f315a195da2182))
- **storage:** No progress report for oneshot write ( [#12746](https://github.com/googleapis/google-cloud-go/issues/12746)) ( [b97c286](https://github.com/googleapis/google-cloud-go/commit/b97c286ec369a10a81b1a8a3a1aae18b46d2dfbc))

##### Performance Improvements

- **storage:** Pipeline gRPC writes ( [#12422](https://github.com/googleapis/google-cloud-go/issues/12422)) ( [1f2c5fe](https://github.com/googleapis/google-cloud-go/commit/1f2c5fe2843724302086fe04cb8dab8b515969c5))

### Java

### Changes for [google-cloud-storage](https://github.com/googleapis/java-storage)

#### [2.58.0](https://github.com/googleapis/java-storage/compare/v2.57.0...v2.58.0) (2025-09-23)

##### Features

- **storagecontrol:** Add GetIamPolicy, SetIamPolicy, and TestIamPermissions RPCs ( [c884551](https://github.com/googleapis/java-storage/commit/c884551048a323f2a3fd7aaf4fce469d4d4f543e))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.2 ( [984f8ca](https://github.com/googleapis/java-storage/commit/984f8ca23a38c7a892a2256a694b72431e44aa27))
- Fix appendable upload finalization race condition ( [#3295](https://github.com/googleapis/java-storage/issues/3295)) ( [485be18](https://github.com/googleapis/java-storage/commit/485be184c08c7b857d8c9a9443f32903df879b23))
- Fix IllegalMonitorStateException thrown from BlobAppendableUpload.isOpen() ( [#3302](https://github.com/googleapis/java-storage/issues/3302)) ( [aa90468](https://github.com/googleapis/java-storage/commit/aa904688b784d7427454318196ef88628e415246))
- Update object context diff logic to be shallow rather than deep ( [#3287](https://github.com/googleapis/java-storage/issues/3287)) ( [2fd15f6](https://github.com/googleapis/java-storage/commit/2fd15f69e93a3df2b8dbbd4f08edd07c087e957c))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.2 ( [#3298](https://github.com/googleapis/java-storage/issues/3298)) ( [1489f3a](https://github.com/googleapis/java-storage/commit/1489f3a74c8a27f0888c40600c83adedcfd9a9ec))
- Update googleapis/sdk-platform-java action to v2.62.2 ( [#3299](https://github.com/googleapis/java-storage/issues/3299)) ( [c3b05ac](https://github.com/googleapis/java-storage/commit/c3b05ac8798140f9ddcab098948a3a2f3638dc6b))

**Container Optimized OS**

### cos-beta-125-19216-0-62

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.46](https://cos.googlesource.com/third_party/kernel/+/96bbdbf724fadf236b71f17314bc6e716a7e2031) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.62/lakitu/gpu_driver_versions.textproto) |

Updated app-admin/node-problem-detector to v0.8.21.

Updated golang.org/x/oauth2, golang.org/x/net,
golang.org/x/crypto, and github.com/golang-jwt/jwt/v5 in Docker.

Fixed CVE-2025-39882 in the Linux kernel.

Fixed KCTF-0aeb54a in the Linux Kernel.

Fixed CVE-2025-39884 in the Linux kernel.

Fixed CVE-2025-40300 in the Linux kernel.

Fixed CVE-2025-39881 in the Linux kernel.

Fixed CVE-2025-39883 in the Linux kernel.

### cos-dev-129-19290-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.48](https://cos.googlesource.com/third_party/kernel/+/062ea04d39b48ae7b92268575cd91677e97dd59d) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19290.0.0/lakitu/gpu_driver_versions.textproto) |

Updated the Linux kernel to v6.12.48.

Added CPU balloon support for ARM CPUs.

Added support for the fwctl subsystem and the Mellanox fwctl driver for ARM64.

Upgraded sys-auth/pambase to v20250906.

Upgraded app-admin/google-guest-configs to v20250913.00.

Upgraded dev-libs/expat to v2.7.2.

Updated golang.org/x/oauth2, golang.org/x/net, golang.org/x/crypto, and github.com/golang-jwt/jwt/v5 in Docker.

### cos-117-18613-339-77

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/38b7911a3e469f3db4aeeb6e29daae6617e47384) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.77/lakitu/gpu_driver_versions.textproto) |

Updated golang.org/x/crypto, golang.org/x/net,
golang.org/x/oauth2, and github.com/golang-jwt/jwt/v4 in Docker.

Updated dev-python/jinja to v3.1.6. This resolves
CVE-2024-56326, CVE-2024-56201 and CVE-2025-27516.

Fixed KCTF-0aeb54a in the Linux Kernel.

Fixed CVE-2025-39881 in the Linux kernel.

Fixed CVE-2025-39883 in the Linux kernel.

Fixed CVE-2025-40300 in the Linux kernel.

### cos-113-18244-448-58

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.151](https://cos.googlesource.com/third_party/kernel/+/cdea5873474cabb0b26402f65fdcc1df608af567) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.58/lakitu/gpu_driver_versions.textproto) |

Added support for NVIDIA driver v580.82.07.
Updated all latest driver version and default driver
versions for NVIDIA\_B200 to v580.82.07.

Updated dev-python/jinja to v3.1.6. This resolves
CVE-2024-56326, CVE-2024-56201 and CVE-2025-27516.

Fixed KCTF-0aeb54a in the Linux Kernel.

Fixed CVE-2025-39881 in the Linux kernel.

Fixed CVE-2025-39883 in the Linux kernel.

Fixed CVE-2025-40300 in the Linux kernel.

### cos-121-18867-199-80

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/0e0315b16868f789862900711ad3d92750ea17c5) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.80/lakitu/gpu_driver_versions.textproto) |

Updated golang.org/x/oauth2, golang.org/x/net,
golang.org/x/crypto, and github.com/golang-jwt/jwt/v5 in Docker.

Updated dev-python/jinja to v3.1.6. This resolves
CVE-2024-56326, CVE-2024-56201 and CVE-2025-27516.

Fixed KCTF-0aeb54a in the Linux Kernel.

Fixed CVE-2025-39881 in the Linux kernel.

Fixed CVE-2025-39883 in the Linux kernel.

Fixed CVE-2025-40300 in the Linux kernel.

**Dataplex**

Column-level lineage is generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).
The feature provides a granular view of your data by tracking the flow between individual columns within tables. You can perform functions such as root cause analysis, impact analysis, and data source verification for specific columns. Column-level lineage is only supported for BigQuery jobs. For more information about column-level lineage, see [Column-level lineage](https://docs.cloud.google.com/dataplex/docs/lineage-views#column-level-lineage).

**Google Kubernetes Engine**

#### (2025-R40) Version updates

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2599000
 - 1.28.15-gke.2697000
 - 1.29.15-gke.1820000
 - 1.29.15-gke.1936000
 - 1.30.14-gke.1108000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1108000
 - 1.33.4-gke.1134000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

To improve security and workload isolation, GKE has introduced a new, dedicated service agent for logging and monitoring of GKE nodes on clusters running version 1.33 and later. For more information, see [GKE service agents](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/service-accounts#gke-service-agents).

#### What's changing?

GKE will now use the following service agent for logging and monitoring on your nodes:

`service-{PROJECT_NUMBER}@gcp-sa-gkenode.iam.gserviceaccount.com`

This service agent has the minimal permissions GKE needs to operate nodes, which are included in the [`role/container.defaultNodeServiceAgent` IAM role](https://docs.cloud.google.com/iam/docs/roles-permissions/container#container.defaultNodeServiceAgent).

Using a dedicated service agent helps to isolate the requirements of GKE-managed workloads from your own workloads.

#### What's the impact?

- This change affects only _GKE system workloads_, which will now use the new service agent for their logging and monitoring capabilities. Your own workloads are not impacted.
- You might notice missing logs or metrics for your nodes if the new service agent doesn't have the necessary permissions.

#### What do I need to do?

In the vast majority of cases, no action is needed, as the role `role/container.defaultNodeServiceAgent` has been automatically granted to the new GKE Node Service Agent on your cluster project.

However, you will need to re-apply the role `role/container.defaultNodeServiceAgent` to the new service agent in the following scenarios:

- You have automation that might have removed this role.
- You notice missing logs or metrics for your nodes.

You can find the full list of permissions for this role in the [IAM documentation](https://docs.cloud.google.com/iam/docs/roles-permissions/container#container.defaultNodeServiceAgent).

#### (2025-R40) Version updates

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1316000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1316000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.30.14-gke.1036000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R40) Version updates

- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1316000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.0-gke.2201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1150000
 - 1.33.4-gke.1245000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R40) Version updates

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1108000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1108000
 - 1.33.4-gke.1134000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R40) Version updates

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1036000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.

#### (2025-R40) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1316000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
 - [1.34.0-gke.2201000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1150000
 - 1.33.4-gke.1245000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Regular channel

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1108000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1108000
 - 1.33.4-gke.1134000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Stable channel

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1036000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.

### Extended channel

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2599000
 - 1.28.15-gke.2697000
 - 1.29.15-gke.1820000
 - 1.29.15-gke.1936000
 - 1.30.14-gke.1108000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1108000
 - 1.33.4-gke.1134000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### No channel

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1316000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following node versions are now available:
 - [1.28.15-gke.2730000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1971000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1316000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1265000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1072000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.5-gke.1080000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1335)
- The following versions are no longer available:
 - 1.30.14-gke.1036000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

**Oracle Database@Google Cloud**

For Exadata Database Service, Oracle Database@Google Cloud supports region `australia-southeast2` (Melbourne, Australia).

For a full list of supported locations, see [Regional availability](https://docs.cloud.google.com/oracle/database/docs/available-configurations#regions)

**Pub/Sub**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-pubsub](https://github.com/googleapis/java-pubsub)

#### [1.141.5](https://github.com/googleapis/java-pubsub/compare/v1.141.4...v1.141.5) (2025-09-24)

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.2 ( [c02d304](https://github.com/googleapis/java-pubsub/commit/c02d304f5213410eda5f26fe98c96a5c1d4bf9d8))

##### Dependencies

- Update actions/checkout action to v5 ( [#2539](https://github.com/googleapis/java-pubsub/issues/2539)) ( [83144e6](https://github.com/googleapis/java-pubsub/commit/83144e6d4110fbe15f4357270a292cfcbcc35dd6))
- Update actions/github-script action to v8 ( [#2542](https://github.com/googleapis/java-pubsub/issues/2542)) ( [0e6f0da](https://github.com/googleapis/java-pubsub/commit/0e6f0daccfdca248b3b80ef7dfb0bd7a4baa607c))
- Update dependency com.google.cloud:google-cloud-bigquery to v2.55.0 ( [#2553](https://github.com/googleapis/java-pubsub/issues/2553)) ( [15b9e66](https://github.com/googleapis/java-pubsub/commit/15b9e66f27cd6e57b808b96f3e15f08b1f0d7727))
- Update dependency com.google.cloud:google-cloud-core to v2.60.1 ( [#2543](https://github.com/googleapis/java-pubsub/issues/2543)) ( [fbb45ce](https://github.com/googleapis/java-pubsub/commit/fbb45cee9e3740f8ac94b5fbaa65b97b8db09b1e))
- Update dependency com.google.cloud:google-cloud-storage to v2.57.0 ( [#2547](https://github.com/googleapis/java-pubsub/issues/2547)) ( [133f8c7](https://github.com/googleapis/java-pubsub/commit/133f8c7995880c2d1e75b69d61c50254d4f9fede))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.2 ( [#2558](https://github.com/googleapis/java-pubsub/issues/2558)) ( [0623ac5](https://github.com/googleapis/java-pubsub/commit/0623ac54f735b076ccee165fc59a4a088309766a))
- Update dependency com.google.protobuf:protobuf-java-util to v4.32.1 ( [#2551](https://github.com/googleapis/java-pubsub/issues/2551)) ( [49722cb](https://github.com/googleapis/java-pubsub/commit/49722cb65e3b7cad01cf4389e1cf716a6ac1eb03))
- Update googleapis/sdk-platform-java action to v2.62.2 ( [#2559](https://github.com/googleapis/java-pubsub/issues/2559)) ( [3f1d901](https://github.com/googleapis/java-pubsub/commit/3f1d90186899efe035179363408979a372e85a56))

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [pubsub/apiv1](https://github.com/googleapis/google-cloud-go/tree/main/pubsub/apiv1)

#### [2.1.0](https://github.com/googleapis/google-cloud-go/compare/pubsub/v2/v2.0.1...pubsub/v2/v2.1.0) (2025-09-25)

##### Features

- **pubsub/v2:** Add subscriber shutdown options ( [#12829](https://github.com/googleapis/google-cloud-go/issues/12829)) ( [14c3887](https://github.com/googleapis/google-cloud-go/commit/14c3887819c7bfdf3de661ec807fa82b6bb3183e))

**Spanner**

You can now create BigQuery [non-incremental materialized views over Spanner data](https://cloud.google.com/bigquery/docs/materialized-views-create#spanner) to improve query performance by periodically caching results. This feature is in [Preview](https://cloud.google.com/products/#product-launch-stages).

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [spanner/admin/database/apiv1](https://github.com/googleapis/google-cloud-go/tree/main/spanner/admin/database/apiv1)

#### [1.86.0](https://github.com/googleapis/google-cloud-go/compare/spanner/v1.85.1...spanner/v1.86.0) (2025-09-26)

##### Features

- **spanner:** Support "readOnly" column tag parsing for Go struct operations ( [#12895](https://github.com/googleapis/google-cloud-go/issues/12895)) ( [003abca](https://github.com/googleapis/google-cloud-go/commit/003abca9172082ad1f2fbcc9b37639f389ade8ee))

##### Bug Fixes

- **spanner:** Use fresh context for rollback ( [#12897](https://github.com/googleapis/google-cloud-go/issues/12897)) ( [99c7eeb](https://github.com/googleapis/google-cloud-go/commit/99c7eeb6ff95af9c967c78764069f752d3c26d34))

## September 28, 2025

**Google SecOps**

**Forwarder component: end-of-life and migration**

The forwarder component is being phased out of the Google SecOps platform and will reach end-of-life (EOL) in January 2027. This impact will change all any data collection pipelines that currently use the forwarder.

**Action required**: If you're currently using the forwarder component, you must migrate your data collection workflows to an alternative mechanism before April 1, 2027. You'll need to use another data pipeline management application for log ingestion.

We recommend that you migrate to the [Bindplane OpenTelemetry (OTel) collector](https://docs.cloud.google.com/chronicle/docs/ingestion/use-bindplane-agent), which provides a scalable, open-standard solution for log and metric ingestion.

The following are key dates to note:

- **Apr 1, 2026**: New Google SecOps customers cannot use the forwarder component.
- **Jan 1, 2027**: The forwarder is officially EOL. No further patches, including security patches, will be released.
- **Apr 1, 2027**: Data is no longer allowed to be ingested from the forwarder component.

**Update CrowdStrike API permissions before decommission**

CrowdStrike is decommissioning its Detects API on September 30, 2025. This API
has been replaced by the Alerts API. To ensure that your data feeds continue without
interruption, you may need to update your API permissions.

This change impacts you if your Google SecOps tenant meets both of the following conditions:

- You use the CrowdStrike Detection Monitoring API connector, which ingests the `CS_DETECTS` log type.
- The CrowdStrike API client configured for that feed lacks the permissions to read alerts Read.

To prevent disruption to your CrowdStrike data ingestion, you must update your API
client permissions before September 30, 2025.
Follow the instructions in [Migrate from CrowdStrike Detects API to Alerts API](https://docs.cloud.google.com/chronicle/docs/detection/migrate-detects-api-to-alerts-api)
to migrate your configuration to use the Alerts API.

For more details, see [CrowdStrike’s official decommissioning notice](https://supportportal.crowdstrike.com/s/article/Tech-Alert-30-Day-Notice-Planned-Decommission-Announcement-of-the-DetectionSummaryEvent-and-detects-API).

**Podman support for Remote Agents**

You can now install a Remote Agent using Podman. This new functionality provides a streamlined deployment workflow—a lightweight alternative to existing installation methods.
For details, see [Deploy an agent with Podman](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/deploy-agent-with-podman).

**Debian support for remote agents**

You can now install a Remote Agent using Debian. This new functionality provides a streamlined deployment workflow—an alternative to existing installation methods.
For details, see [Deploy an agent with Debian](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/create-agent-with-installer-on-debian).

Remote Agent, Release 2.5.0 contains the following changes:

**Increased Alert Trimming limit for Remote Agent**

The default setting for Alert Trimming has been increased to 25 MB.

**Publisher Connector package size limit enforced**

The maximum allowed size for a Publisher's Connector Package is now limited to 25 MB.

**Google SecOps SIEM**

**Forwarder component: end-of-life and migration**

The forwarder component is being phased out of the Google SecOps platform and will reach end-of-life (EOL) in January 2027. This impact will change all any data collection pipelines that currently use the forwarder.

**Action required**: If you're currently using the forwarder component, you must migrate your data collection workflows to an alternative mechanism before April 1, 2027. You'll need to use another data pipeline management application for log ingestion.

We recommend that you migrate to the [Bindplane OpenTelemetry (OTel) collector](https://docs.cloud.google.com/chronicle/docs/ingestion/use-bindplane-agent), which provides a scalable, open-standard solution for log and metric ingestion.

The following are key dates to note:

- **Apr 1, 2026**: New Google SecOps customers cannot use the forwarder component.
- **Jan 1, 2027**: The forwarder is officially EOL. No further patches, including security patches, will be released.
- **Apr 1, 2027**: Data is no longer allowed to be ingested from the forwarder component.

**Forwarder component: end-of-life and migration**

The forwarder component is being phased out of the Google SecOps platform and will reach end-of-life (EOL) in January 2027. This impact will change all any data collection pipelines that currently use the forwarder.

**Action required**: If you're currently using the forwarder component, you must migrate your data collection workflows to an alternative mechanism before April 1, 2027. You'll need to use another data pipeline management application for log ingestion.

We recommend that you migrate to the [Bindplane OpenTelemetry (OTel) collector](https://docs.cloud.google.com/chronicle/docs/ingestion/use-bindplane-agent), which provides a scalable, open-standard solution for log and metric ingestion.

The following are key dates to note:

- **Apr 1, 2026**: New Google SecOps customers cannot use the forwarder component.
- **Jan 1, 2027**: The forwarder is officially EOL. No further patches, including security patches, will be released.
- **Apr 1, 2027**: Data is no longer allowed to be ingested from the forwarder component.

**Update CrowdStrike API permissions before decommission**

CrowdStrike is decommissioning its Detects API on September 30, 2025. This API has
been replaced by the Alerts API. To ensure that your data feeds continue without
interruption, you may need to update your API permissions.

This change impacts you if your Google SecOps tenant meets both of the following conditions:

- You use the CrowdStrike Detection Monitoring API connector, which ingests the `CS_DETECTS` log type.
- The CrowdStrike API client configured for that feed lacks the permissions to read alerts Read.

To prevent disruption to your CrowdStrike data ingestion, you must update your API
client permissions before September 30, 2025.
Follow the instructions in [Migrate from CrowdStrike Detects API to Alerts API](https://docs.cloud.google.com/chronicle/docs/detection/migrate-detects-api-to-alerts-api)
to migrate your configuration to use the Alerts API.

For more details, see [CrowdStrike’s official decommissioning notice](https://supportportal.crowdstrike.com/s/article/Tech-Alert-30-Day-Notice-Planned-Decommission-Announcement-of-the-DetectionSummaryEvent-and-detects-API).

**Update CrowdStrike API permissions before decommission**

CrowdStrike is decommissioning its Detects API on September 30, 2025. This API
has been replaced by the Alerts API. To ensure that your data feeds continue without
interruption, you may need to update your API permissions.

This change impacts you if your Google SecOps tenant meets both of the following conditions:

- You use the CrowdStrike Detection Monitoring API connector, which ingests the `CS_DETECTS` log type.
- The CrowdStrike API client configured for that feed lacks the permissions to read alerts Read.

To prevent disruption to your CrowdStrike data ingestion, you must update your API
client permissions before September 30, 2025.
Follow the instructions in [Migrate from CrowdStrike Detects API to Alerts API](https://docs.cloud.google.com/chronicle/docs/detection/migrate-detects-api-to-alerts-api)
to migrate your configuration to use the Alerts API.

For more details, see [CrowdStrike’s official decommissioning notice](https://supportportal.crowdstrike.com/s/article/Tech-Alert-30-Day-Notice-Planned-Decommission-Announcement-of-the-DetectionSummaryEvent-and-detects-API).

**Podman support for Remote Agents**

You can now install a Remote Agent using Podman. This new functionality provides a streamlined deployment workflow—a lightweight alternative to existing installation methods.
For details, see [Deploy an agent with Podman](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/deploy-agent-with-podman).

**Debian support for remote agents**

You can now install a Remote Agent using Debian. This new functionality provides a streamlined deployment workflow—an alternative to existing installation methods.
For details, see [Deploy an agent with Debian](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/create-agent-with-installer-on-debian).

Remote Agent, Release 2.5.0 contains the following changes:

**Increased Alert Trimming limit for Remote Agent**

The default setting for Alert Trimming has been increased to 25 MB.

**Publisher Connector package size limit enforced**

The maximum allowed size for a Publisher's Connector Package is now limited to 25 MB.

Release 6.3.62 is being rolled out to the first phase of regions, as outlined in our [Google SecOps release plan](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains the following changes:

**Podman support for Remote Agents**

You can now install a Remote Agent using Podman. This new functionality provides a streamlined deployment workflow—a lightweight alternative to existing installation methods.

For more information, see [Deploy an agent with Podman](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/deploy-agent-with-podman).

**Deploy an agent with Debian**

You can now install a Remote Agent using Debian. This new functionality provides a streamlined deployment workflow—an alternative to existing installation methods.

For more information, see [Deploy an agent with Debian](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/create-agent-with-installer-on-debian).

Remote Agent, Release 2.5.0 contains the following changes:

**Increased Alert Trimming limit for Remote Agent**

The default setting for Alert Trimming has been increased to 25 MB.

**Publisher Connector package size limit enforced**

The maximum allowed size for a Publisher's Connector Package is now limited to 25 MB.

**Google SecOps SOAR**

Release 6.3.62 is being rolled out to the first phase of regions, as outlined in our [Google SecOps release plan](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains the following changes:

**Podman support for Remote Agents**

You can now install a Remote Agent using Podman. This new functionality provides a streamlined deployment workflow—a lightweight alternative to existing installation methods.

For more information, see [Deploy an agent with Podman](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/deploy-agent-with-podman).

**Deploy an agent with Debian**

You can now install a Remote Agent using Debian. This new functionality provides a streamlined deployment workflow—an alternative to existing installation methods.

For more information, see [Deploy an agent with Debian](https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/create-agent-with-installer-on-debian).

Remote Agent, Release 2.5.0 contains the following changes:

**Increased Alert Trimming limit for Remote Agent**

The default setting for Alert Trimming has been increased to 25 MB.

**Publisher Connector package size limit enforced**

The maximum allowed size for a Publisher's Connector Package is now limited to 25 MB.

## September 27, 2025

**Google SecOps**

**Use joins in YARA-L Search queries**

These changes are currently in Preview.

You can now use joins in statistical Search queries that include a `match` section
to correlate data from multiple sources. This feature lets you link related
sources directly within a single query.

For more information, see [Use joins in Search](https://docs.cloud.google.com/chronicle/docs/investigation/search-joins).

**Google SecOps SIEM**

**Use joins in YARA-L Search queries**

These changes are currently in Preview.

You can now use joins in statistical Search queries that include a `match` section
to correlate data from multiple sources. This feature lets you link related
sources directly within a single query.

For more information, see [Use joins in Search](https://docs.cloud.google.com/chronicle/docs/investigation/search-joins).

**Use joins in YARA-L Search queries**

These changes are currently in Preview.

You can now use joins in statistical Search queries that include a `match` section
to correlate data from multiple sources. This feature lets you link related
sources directly within a single query.

For more information, see [Use joins in Search](https://docs.cloud.google.com/chronicle/docs/investigation/search-joins).

[Release 6.3.61](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#September_16_2025) is now available for all regions.

**Google SecOps SOAR**

[Release 6.3.61](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#September_16_2025) is now available for all regions.

**Security Command Center**

Model Armor limits the maximum input size for files and text to 4 MB,
automatically skipping any content that exceeds this threshold.

## September 26, 2025

**Access Approval**

Memorystore for Redis Cluster is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

Memorystore for Valkey is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Access Transparency**

Memorystore for Redis Cluster is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

Memorystore for Valkey is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Compute Engine**

Version `20250926.00` of the guest agent is now available. This guest agent
version introduces the plugin-based architecture to Debian 12.

For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

**Document AI**

Capacity reservation is available for Document AI in
[preview](https://cloud.google.com/products/#product-launch-stages). This lets you
grant capacity to selected processors and maintain a steady real-time, high-volume
processing flow for document processing requests.

For the necessary steps, read [make a capacity reservation\
request](https://cloud.google.com/document-ai/quotas#capacity-reservation).

**Gemini Enterprise**

**Google Agentspace: Manage image and video generation on the web app**

By default, image and video generation are enabled in the Agentspace web app. To turn off these features, admins must navigate to the **Configurations > Feature Management** tab, and turn off the **Enable video generation** and **Enable image generation** options.

**Google Cloud VMware Engine**

VMware Engine `ve2` nodes are now available in the following additional region:

- Doha, Qatar ( `me-central1`, `v-zone-a`)

**Guest Environment**

Version `20250926.00` of the guest agent is now available. This guest agent
version introduces the plugin-based architecture to Debian 12.

For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

**Identity and Access Management**

For Privileged Access Manager, notification emails for grant activation, activation failure,
or denial no longer include approver details.

To learn how to view the approver details, see [Check grant status](https://docs.cloud.google.com/iam/docs/pam-request-temporary-elevated-access#check-status).

[Privileged Access Manager (PAM)](https://docs.cloud.google.com/iam/docs/pam-overview)
offers the following features in [preview](https://cloud.google.com/products#product-launch-stages):

- [Multi-level and multi-party approvals](https://docs.cloud.google.com/iam/docs/pam-overview#mp-approvals)
- [Scope customization](https://docs.cloud.google.com/iam/docs/pam-overview#customize-scope)
- [Service account approvals](https://docs.cloud.google.com/iam/docs/pam-overview#ser-acc-approvals)
- [Inheritance support](https://docs.cloud.google.com/iam/docs/pam-overview#inheritance-support)
- [Notification preferences customization](https://docs.cloud.google.com/iam/docs/pam-overview#customize-settings)
- [Grant withdrawal](https://docs.cloud.google.com/iam/docs/pam-overview#grant-withdrawal)

**NetApp Volumes**

Selective file restore feature is now generally available for Google Cloud NetApp Volumes, supporting the Standard, Premium, and Extreme service levels. For more information, see [Selective file restore](https://cloud.google.com/netapp/volumes/docs/protect-data/about-backups#selective_file_restore).

**Virtual Private Cloud**

The following features of VPC Flow Logs are available in **General Availability**:

- Logging for [RDMA over Falcon transport](https://cloud.google.com/vpc/docs/rdma-network-profiles#overview)
- Enhanced round-trip time precision for TCP and Falcon traffic

For more information, see [About VPC Flow Logs records](https://cloud.google.com/vpc/docs/about-flow-logs-records#record_format).

## September 25, 2025

**Access Approval**

Cloud TPU is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Access Transparency**

Cloud TPU is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**BigQuery**

The
[`ARRAY_FIRST`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/array_functions#array_first),
[`ARRAY_LAST`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/array_functions#array_last),
and
[`ARRAY_SLICE`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/array_functions#array_slice)
GoogleSQL functions are now
[generally available](https://cloud.google.com/products#product-launch-stages) (GA).

BigQuery [data\
canvas](https://docs.cloud.google.com/bigquery/docs/data-canvas#destination_node) now
supports destination table nodes. Destination table nodes let you persist query
results to a new or existing table. This feature is [generally\
available](https://cloud.google.com/products#product-launch-stages) (GA).

**Cloud SQL for MySQL**

Cloud SQL for MySQL now supports minor version 8.0.43. To upgrade your existing instance to the new version, see [Upgrade the database minor version](https://cloud.google.com/sql/docs/mysql/upgrade-minor-db-version).

**Cloud SQL for PostgreSQL**

Cloud SQL Managed Connection Pooling is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)). Managed Connection Pooling lets you scale your workloads by optimizing resource utilization for Cloud SQL instances using pooling. You can now also use [IAM authentication](https://cloud.google.com/sql/docs/postgres/iam-authentication) to secure connections when using Managed Connection Pooling.

For more information, see [Managed Connection Pooling overview](https://cloud.google.com/sql/docs/postgres/managed-connection-pooling).

**Cloud Service Mesh**

Support for the following features will end on **March 17, 2027**:

- [GKE on AWS](https://cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/deprecations/deprecation-announcement)
- [GKE on Azure](https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement)
- EKS Attached Clusters on AWS
- Azure Attached Clusters with AKS

Note that there are no changes to the other features of GKE attached clusters or Google Distributed Cloud (software only or air-gapped),

You must migrate to an alternative service mesh solution or an alternative Istio-based solution using your existing CSM configuration files by March 17, 2027.

**Generative AI on Vertex AI**

New preview models for [**Gemini 2.5 Flash**](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash#2.5-flash-preview) and [**2.5 Flash-Lite**](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash-lite#2.5-flash-lite-preview) are now available. These models are available at the following versioned endpoints:

- `gemini-2.5-flash-preview-09-2025`
- `gemini-2.5-flash-lite-preview-09-2025`

**Google Cloud Contact Center as a Service**

**Web SDK version 2 will be shut down on June 26, 2026**

On June 26, 2025, we announced the launch of [Web SDK version 3](https://cloud.google.com/contact-center/ccai-platform/docs/release-notes#June_26_2025). Starting on **June 26, 2026**, the web SDK v2 will no longer function. Be sure to [update your website](https://cloud.google.com/contact-center/ccai-platform/docs/web-sdk-v3-upgrade) to use the web SDK v3 before that date to avoid breaking your integration with the web SDK. We are no longer adding new features to the web SDK v2.

**Google Kubernetes Engine**

You can now let GKE auto-create node pools with ComputeClasses without having to enable node auto-provisioning for the entire cluster. This provides more granular control over auto-created node pools, enabling you to target specific workloads and optimize resource usage. For more information, see
[Node auto-provisioning and ComputeClasses](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-custom-compute-classes#autoprovisioning-and-compute-classes).

To use this feature, your cluster must meet both of the following requirements:

- Enrolled in the Rapid release channel.
- Running GKE version 1.33.3-gke.1136000 or later.

GKE Standard clusters now support Autopilot features, including the container-optimized compute platform and fully managed nodes, letting you use Autopilot's advantages without migrating to a dedicated Autopilot cluster. For more information, see [Run Autopilot workloads in GKE Standard clusters](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/autopilot-classes-standard-clusters).

To use these features, your cluster must meet the following requirements:

- Enrolled in the Rapid release channel.
- Running GKE version 1.33.1-gke.1107000 or later.

**Issue with A4X machine type compatibility on certain GKE versions**

Certain GKE versions are not compatible with the A4X machine type. The issue is that a Container-Optimized OS (COS) image that these GKE versions depend on was not built as a multi-architecture image. This incompatibility causes an `exec format` error on the Arm-based A4X machines. The issue affects GKE versions 1.33.2-gke.1377000 or later, and any versions earlier than 1.33.4-gke.1036000.

**Google SecOps Marketplace**

New **Apache Kafka** integration

**Microsoft Azure Sentinel**: Version 57.0

- The following new job has been added:

 - **Sync Incidents**

**Any.Run**: Version 8.0

- Updated the available privacy settings in the following actions:

 - **Analyze URL**

 - **Analyze File URL**

 - **Analyze File**

**CrowdStrike Falcon**: Version 64.0

- Updated timeout handling in the following connector:

 - **Crowdstrike Falcon - Streaming Events Connector**
- **Integration**: Updated authentication to support multi-tenancy execution.


**Google Workspace**: Version 21.0

- Expanded capabilities of the following action:

 - **List OU Of Account**
- Updated processing of the organization unit inside the following actions:

 - **Block Extension**

 - **Delete Extension**

 - **List OU Of Account**

**Orca Security**: Version 12.0

- **Integration**: (REGRESSIVE) Updated to support the latest API version.

Ontology has been updated. Overwrite current ontology mapping to align
with the new API alert structure.


**Google Chronicle**: Version 65.0

- Updated the filtering mechanism of the following action:

 - **Get Data Tables**

**Google SecOps SIEM**

New **Apache Kafka** integration

**Microsoft Azure Sentinel**: Version 57.0

- The following new job has been added:

 - **Sync Incidents**

**Any.Run**: Version 8.0

- Updated the available privacy settings in the following actions:

 - **Analyze URL**

 - **Analyze File URL**

 - **Analyze File**

**CrowdStrike Falcon**: Version 64.0

- Updated timeout handling in the following connector:

 - **Crowdstrike Falcon - Streaming Events Connector**
- **Integration**: Updated authentication to support multi-tenancy execution.


**Google Workspace**: Version 21.0

- Expanded capabilities of the following action:

 - **List OU Of Account**
- Updated processing of the organization unit inside the following actions:

 - **Block Extension**

 - **Delete Extension**

 - **List OU Of Account**

**Orca Security**: Version 12.0

- **Integration**: (REGRESSIVE) Updated to support the latest API version.

Ontology has been updated. Overwrite current ontology mapping to align
with the new API alert structure.


**Google Chronicle**: Version 65.0

- Updated the filtering mechanism of the following action:

 - **Get Data Tables**

**Google SecOps SOAR**

New **Apache Kafka** integration

**Microsoft Azure Sentinel**: Version 57.0

- The following new job has been added:

 - **Sync Incidents**

**Any.Run**: Version 8.0

- Updated the available privacy settings in the following actions:

 - **Analyze URL**

 - **Analyze File URL**

 - **Analyze File**

**CrowdStrike Falcon**: Version 64.0

- Updated timeout handling in the following connector:

 - **Crowdstrike Falcon - Streaming Events Connector**
- **Integration**: Updated authentication to support multi-tenancy execution.


**Google Workspace**: Version 21.0

- Expanded capabilities of the following action:

 - **List OU Of Account**
- Updated processing of the organization unit inside the following actions:

 - **Block Extension**

 - **Delete Extension**

 - **List OU Of Account**

**Orca Security**: Version 12.0

- **Integration**: (REGRESSIVE) Updated to support the latest API version.

Ontology has been updated. Overwrite current ontology mapping to align
with the new API alert structure.


**Google Chronicle**: Version 65.0

- Updated the filtering mechanism of the following action:

 - **Get Data Tables**

**Looker Studio**

**Table charts support up to 10 sort fields**

Report editors can now configure up to 10 sort fields for table charts.

[Learn more about configuring sort fields for table charts](https://cloud.google.com/looker/docs/studio/table-reference#default-sort).

**Looker connector enhancements**

Looker data sources now display the names of fields without their prepended view names. Fields are now nested under their corresponding views.

[Learn more about how Looker Explore data appears in Looker Studio](https://cloud.google.com/looker/docs/studio/looker-explore-data-on-a-looker-studio-report).

**User interface change: "Add quick filter" is now "Add filter"**

We've made a wording change to the filter bar in the report editor. The button label that previously said "Add quick filter" is now "Add filter." The functionality of quick filters hasn't changed. [Learn more about quick filters](https://cloud.google.com/looker/docs/studio/add-a-quick-filter).

**Partner connection launch update**
The following partner connectors have been added to the [Looker Studio Connector Gallery](https://lookerstudio.google.com/data):

- [Odoo Appointment AppiWorks](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyKBjl1L9qGPkR-ERD4_BLQolUiCALNF7ppooIKVsg8FHM6B1OwQ3XjnU-BpPm6Sj_4hA) by Jivrus Technologies. Sources: Odoo Appointments
- [Snowflake](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzSAJfSriuVnEgcbc2z9A_-SnEQUrRhoUeZudlMo_t85zRzdriQ7wrrdMl3cAAB4-t9) by Supermetrics. Sources: Snowflake
- [GA4 Annotations](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyWc3cRhp0s7dBwqFP1HNNQMJgPbRtZoLoeU1-qEvFpIO3uUTlQqFHRGzAIi6hjwHGQ) by ReallyGoodData. Sources: Google Analytics
- [800.com Call Analytics](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbwFxudGjImI2xkftCwjNjlXofJys5t0moeiaC2OiYa2jDhGLzNKzWqlVWbJInrDUGkf) by [800.com](http://800.com/). Sources: 800com
- [TikTok Shop](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyhewrvIcVbREi1zLgeRkcoN7j1kksA9b5avAZ4d5OcN43qwuIRpKEU7P_pAzwRU3vZ3Q) by Supermetrics. Sources: Tiktok Shop
- [seoClarity Keyword Details](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzvh7g6vDntUVul6HqdZ4ZvbhCchnJGwbwiwTrNQlsmSXwKWkrKkNVktd4d0Ix9JY-t) by seoClarity. Sources: Seoclarity
- [seoClarity Domain Summary](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbxVxqmXgZ9TIXxl53hh9d9VWBJNMx6v9l7WE11MpeBA44znnIL5N64RNd6NaHak5ohfIw) by seoClarity. Sources: Seoclarity

The following partner connectors were released during the week of Sep 15, 2025:

- [Odoo Subscription AppiWorks](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbxMRNCFSH7HapyVJ7bVqy5xO6RG2uhhGmJghsWu7j-VUgKLb0z7trA--1tGQnsy0lIi) by Jivrus Technologies. Sources: OdOo Subscription
- [Amazon DSP](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbxI7H3509PmHuXeMH0tTPP8eNdXZSX-S557j6vGsiBO7WuE4j0FBXmCWLm8HeetGX5L) by Dataslayer. Sources: Amazon Ads
- [Etsy](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyy47DbcXHBaT030gT2DaP5BVF695ackMNZ--R0xYddjCRvFamIhPlEXg0ZvIVsu9g6) by Power My Analytics. Sources: Etsy
- [SeoSamba CRM](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycby830zJaL54q2fBJD0-TUvQqbmDgmu8rn7zIrpyQ0iIw0Tkw3m5a7A6zcAJqdx-eHajFQ) by SeoSamba. Sources: Seosamba CRM
- [Google BigQuery](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyScsUpnZ0qg5-27_nFnoK6lv-MFFjAhZeCq5cB-e1qcpucAuqRMB7v7Y3EkzIg_XysgA) by Supermetrics. Sources: Google BigQuery
- [Microsoft Ads](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbxfiswH68PUPg49b4HYo67snSv6ryTYVs6nbv6kDvfVdlthnV4Ctk87IpeqST-kADi-) by Porter Metrics. Sources: Microsoft Ads
- [Outbrain DSP](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbx0daIKIS3Y8eQkSoMvCceTwM0Og1UGIMbSBp4R5pi8JuKhKL-vnDEDfIEKTl8R0WCT) by Catchr. Sources: Outbrain
- [The Trade Desk](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzAxz0lvl8vvnyWF7MuK6vP9hQ2LsdWbBPNjqR-SUOj-L8AG7ZiLMPTERGIC0Mag3DxQQ) by Catchr. Sources: The Trade Desk
- [Close.com](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzgWpNdMcGAFgg0dHRmXTF8KB78QzIkJQjSvmXQHwUnWHU6Dc-1k9Y8sm9RflEoJTnFRA) by Windsor.ai. Sources: Close
- [Odoo Invoice AppiWorks](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzEmnybF5t-t_0x5DjpPH2rfUSOcPiDu_CeOEggi4r18nGy5zRHyuGaZZhAG4FnogsN) by Jivrus Technologies. Sources: Odoo Invoice

**Spanner**

The Cassandra interface for Spanner is now generally available. The Cassandra interface lets you take advantage of Spanner's fully managed, scalable, and highly available infrastructure using familiar Cassandra tools and syntax. For more information, see [Cassandra interface](https://cloud.google.com/spanner/docs/non-relational/cassandra-overview), [Migrate from Cassandra to Spanner](https://cloud.google.com/spanner/docs/non-relational/migrate-from-cassandra-to-spanner), and [Connect to Spanner using the Cassandra interface](https://cloud.google.com/spanner/docs/non-relational/connect-cassandra-adapter).

**Virtual Private Cloud**

The following features of VPC Flow Logs are available in **General Availability** through the Network Management API:

- [Enabling VPC Flow Logs for an organization](https://cloud.google.com/vpc/docs/using-flow-logs#enable-organization)
- [Enabling VPC Flow Logs for a VPC network](https://cloud.google.com/vpc/docs/using-flow-logs#enable-network)
- [Enabling VPC Flow Logs for a subnet](https://cloud.google.com/vpc/docs/using-flow-logs#network-management)

For more information, see [Supported configurations](https://cloud.google.com/vpc/docs/flow-logs#configurations).

## September 24, 2025

**AlloyDB for PostgreSQL**

You can [create and manage query plan patches](https://cloud.google.com/alloydb/docs/create-manage-query-plan-patches). Query plan patches let you specify the details of the execution plan of your queries. This feature is [generally available (GA)](https://cloud.google.com/products#product-launch-stages).

**Apigee UI**

On September 24, 2025, we released an updated version of Apigee.

**ApigeeBackendService for the Apigee Operator for Kubernetes (GA)**

The ApigeeBackendService resource for the Apigee Operator for Kubernetes is [Generally Available (GA)](https://cloud.google.com/products#product-launch-stages).

This new resource enables the integration of the Apigee Operator for Kubernetes with the [Google Kubernetes Engine (GKE) Inference Gateway](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-gke-inference-gateway). The GKE Inference Gateway is an extension to the GKE Gateway that provides optimized routing and load balancing for serving generative Artificial Intelligence (AI) workloads. It simplifies the deployment, management, and observability of AI inference workloads.

With this new integration, GKE Inference Gateway users can now leverage Apigee's full suite of features to manage, govern and monetize their AI workload through APIs.

To learn more, see [Create an ApigeeBackendService](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-apigeebackendservice).

**Apigee hybrid**

### Apigee Operator for Kubernetes for Apigee Hybrid (Preview)

On September 24, 2025 we released the Apigee Operator for Kubernetes for Apigee Hybrid 1.15.0 and newer.

The Apigee Operator for Kubernetes allows you to perform API management tasks, such as defining API products and operations, using Kubernetes tools. This preview release allows you to integrate this capability with your Apigee hybrid (v1.15.0 or newer) installation.

For more information, see:

- [Apigee Operator for Kubernetes overview](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-overview)
- [Install the Apigee Operator for Kubernetes for Apigee hybrid](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install-hybrid)

**BigQuery**

BigQuery ML now supports
[visualization of model monitoring metrics](https://docs.cloud.google.com/bigquery/docs/model-monitoring-overview#monitoring_visualization).
This feature lets you use charts and graphs to
[analyze model monitoring function output](https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/run-monitoring-job#analyze_monitoring_job_results).
You can use metric visualization with the
[`ML.VALIDATE_DATA_SKEW`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-validate-data-skew)
and
[`ML.VALIDATE_DATA_DRIFT`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-validate-data-drift)
functions. This feature is
[generally available](https://cloud.google.com/products/#product-launch-stages)
(GA).

For command-line users, BigQuery is now integrated with the Gemini CLI to provide an agentic CLI experience. Using the dedicated [Gemini CLI extensions for BigQuery](https://cloud.google.com/bigquery/docs/develop-with-gemini-cli), you can search, explore, analyze, and gain insights from your data by asking natural language questions, generating forecasts, and running contribution analysis directly from the command line. This feature is available in beta.

**Cloud Run**

Support for setting multiple environment variables using the `.env` file is in General Availability (GA). For more information, see [Configure environment variables for services](https://cloud.google.com/run/docs/configuring/services/environment-variables.md#set_multiple_environment_variables), [jobs](https://cloud.google.com/run/docs/configuring/jobs/environment-variables.md#set_multiple_environment_variables), and [worker pools](https://cloud.google.com/run/docs/configuring/workerpools/environment-variables.md#set_multiple_environment_variables).

**Cloud SQL for MySQL**

Cloud SQL for MySQL 8.4.5 is upgraded to MySQL 8.4.6. For more information, see the [MySQL 8.4.6 Release Notes](https://dev.mysql.com/doc/relnotes/mysql/8.4/en/news-8-4-6.html).

**Config Connector**

Config Connector version 1.134.1 is now available.

Bug Fixes:

- [#5230](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/5230): Fixed an issue that could lead to premature certificate rotation by ensuring errors are not swallowed when reading a Secret.
- [#5231](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/5231): Add more verbose logging during certificate validation to assist with debugging.

**Container Optimized OS**

### cos-beta-125-19216-0-53

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.46](https://cos.googlesource.com/third_party/kernel/+/6963667c07329fd67fdfa97b2c039c916e93a348) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.53/lakitu/gpu_driver_versions.textproto) |

Updated cos-gpu-installer to v2.5.7.

Added support for the fwctl subsystem and the Mellanox fwctl driver for ARM64.

Added support for NVIDIA driver v580.82.07.
Updated all latest driver version and default driver
versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.82.07.

Upgraded dev-libs/libxslt to version 1.1.43-r1.

Updated the Linux kernel to v6.12.46.

Upgraded dev-libs/libxml2 to version 2.13.9. This fixes
CVE-2025-9714.

Runtime sysctl changes:

- Changed: fs.file-max: 811500 -> 811534

Enabled Coherent Driver Memory Management by default when installing GPU drivers on GB2000.

### cos-117-18613-339-70

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/6132d6c35a2b10e178a2cc0eb1df4f55ed0bea3e) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.70/lakitu/gpu_driver_versions.textproto) |

Updated cos-gpu-installer to v2.5.7.

Updated golang.org/x/crypto in google-osconfig-agent to v0.31.0.

Added support for NVIDIA driver v580.82.07.
Updated all latest driver version and default driver
versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.82.07.

Upgraded dev-libs/libxslt to version 1.1.43-r1.

Updated the Linux kernel to v6.6.105.

Upgraded dev-libs/libxml2 to version 2.13.9. This fixes
CVE-2025-9714.

Runtime sysctl changes:

- Changed: fs.file-max: 811774 -> 811794

Enabled Coherent Driver Memory Management by default when installing GPU drivers on GB2000.

### cos-113-18244-448-50

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.151](https://cos.googlesource.com/third_party/kernel/+/cf1698d307efdf83b0d49811c6702f5c476d3347) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.50/lakitu/gpu_driver_versions.textproto) |

Updated cos-gpu-installer to v2.5.7.

Updated golang.org/x/crypto in google-guest-agent to v0.31.0.

Updated golang.org/x/crypto in google-osconfig-agent to v0.31.0.

Upgraded dev-libs/libxslt to version 1.1.43-r1.

Updated the Linux kernel to v6.1.151.

Upgraded dev-libs/libxml2 to version 2.13.9. This fixes
CVE-2025-9714.

Runtime sysctl changes:

- Changed: fs.file-max: 811983 -> 812054

Enabled Coherent Driver Memory Management by default when installing GPU drivers on GB2000.

### cos-dev-129-19284-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.47](https://cos.googlesource.com/third_party/kernel/+/cae186e568245769d61ab1cff0f14366822276c7) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19284.0.0/lakitu/gpu_driver_versions.textproto) |

Updated cos-gpu-installer to v2.5.7.

Updated the Linux kernel to v6.12.47.

Added support for NVIDIA driver v580.82.07.
Updated all latest driver version and default driver
versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.82.07.

Upgraded dev-libs/libxslt to version 1.1.43-r1.

Upgraded dev-libs/libxml2 to version 2.13.9. This fixes
CVE-2025-9714, CVE-2025-32415 and CVE-2025-32414.

Runtime sysctl changes:

- Changed: fs.file-max: 811423 -> 811483
- Changed: net.ipv4.udp\_mem: 188034 250715 376068 -> 188034 250714 376068

Enabled Coherent Driver Memory Management by default when installing GPU drivers on GB2000.

### cos-109-17800-570-50

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.151](https://cos.googlesource.com/third_party/kernel/+/a4114b18351d2a6e0d84a3c7b02e4513ced87fcf) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/17800.570.50/lakitu/gpu_driver_versions.textproto) |

Updated cos-gpu-installer to v2.5.7.

Updated golang.org/x/crypto in google-osconfig-agent to v0.31.0.

Upgraded dev-libs/libxslt to version 1.1.43-r1.

Updated the Linux kernel to v6.1.151.

Upgraded dev-libs/libxml2 to version 2.13.9. This fixes
CVE-2025-9714.

Runtime sysctl changes:

- Changed: fs.file-max: 812272 -> 812258

Enabled Coherent Driver Memory Management by default when installing GPU drivers on GB2000.

### cos-121-18867-199-73

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/6b5ca3235d0b2ee0728b27431e9c285a91583f4c) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.73/lakitu/gpu_driver_versions.textproto) |

Updated cos-gpu-installer to v2.5.7.

Added support for NVIDIA driver v580.82.07. Updated all latest driver version and default driver versions for NVIDIA\_GB200 and NVIDIA\_B200 to v580.82.07.

Upgraded dev-libs/libxslt to version 1.1.43-r1.

Upgraded dev-libs/libxml2 to version 2.13.9. This fixes
CVE-2025-9714.

Runtime sysctl changes:

- Changed: fs.file-max: 811710 -> 811752

Enabled Coherent Driver Memory Management by default when installing GPU drivers on GB2000.

**Dataflow**

For jobs that use GPUs, Dataflow now supports the flex-start provisioning model. This flex-start provisioning model can improve your ability to get access to constrained GPU resources for short-duration workloads. This feature is available in Preview and is for batch pipelines only. For more information, see [Configure a provisioning model](https://cloud.google.com/dataflow/docs/gpu/use-gpus#optional_configure_a_provisioning_model).

**Eventarc**

Eventarc Advanced support for [publishing events from multiple projects](https://cloud.google.com/eventarc/advanced/docs/publish-events/publish-events-google-sources#multiple-projects) is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Gemini Enterprise**

**Google Agentspace: Knowledge base filter for catalog entities in ServiceNow connectors (GA)**

In your ServiceNow connectors, you can filter your knowledge base entities by catalog IDs. This lets you selectively ingest only those catalog entities whose `catalogSysId` matches the filter.
If no values are specified, then the connector ingests all catalog entities. This feature is Generally available (GA).

For information about ServiceNow connectors, see [Connect ServiceNow](https://cloud.google.com/agentspace/docs/connect-servicenow).

**Google Agentspace: Interface updates**

- File uploads can be canceled at any time.
- The Star and Share buttons now appear after a user has initiated a session by submitting a prompt.

**Generative AI on Vertex AI**

Access to Gemini's 1.5 models has been discontinued. For more information, see our [Model versions](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions) page.

**Google Cloud Armor**

Cloud Armor's support for Network Threat Intelligence (NTI) in [globally scoped edge security policies](https://docs.cloud.google.com/armor/docs/security-policy-overview#expandable-1) for Media CDN edge cache services is Generally Available.

Cloud Armor's support for Autonomous System Numbers (ASNs) in [globally scoped edge security policies](https://docs.cloud.google.com/armor/docs/security-policy-overview#expandable-1) for Media CDN edge cache services is Generally Available.

**Google Cloud Managed Service for Apache Kafka**

Integration with [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/supported-products#table_managed_kafka) is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Google Cloud VMware Engine**

All 3-year [Committed Use Discounts (CUDs)](https://docs.cloud.google.com/docs/cuds) for VMware Engine `ve1` SKUs are now End-of-Sale across all regions where the service is available.

The following specific 3-year commitments are impacted by this change:

- 3-year commitment (monthly payments), Fully Licensed Pricing - "postpaid"
- 3-year commitment (upfront payments), Fully Licensed Pricing - "prepay"
- 3-year commitment (monthly payments), Fully Licensed convertible commitment - "postpaid"
- 3-year commitment (upfront payments), Fully Licensed convertible commitment - "prepay"
- 3-year commitment (monthly payments), Portable License Pricing - "postpaid"
- 3-year commitment (upfront payments), Portable License Pricing - "prepay"
- 3-year commitment (monthly payments), Protected License Pricing - "postpaid"
- 3-year commitment (upfront payments), Protected License Pricing - "prepay"

Refer to [VMware Engine node types](https://docs.cloud.google.com/vmware-engine/docs/concepts-node-types) for the regional availability of `ve1` SKUs.

**Google Distributed Cloud (software only) for VMware**

Google Distributed Cloud (software only) for VMware 1.32.500-gke.48 is now available for [download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/downloads). To upgrade, see [Upgrade a cluster](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/upgrading). Distributed Cloud 1.32.500-gke.48 runs on Kubernetes v1.32.8-gke.500.

If you are using a third-party storage vendor, check the [GDC Ready storage partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document to make sure the storage vendor has already passed the qualification for this release.

After a release, it takes approximately 7 to 14 days for the version to become available for use with [GKE On-Prem API clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/cluster-lifecycle-management-tools): the Google Cloud console, the gcloud CLI, and Terraform.

The following issues were fixed in 1.32.500-gke.48:

- Fixed vulnerabilities listed in [Vulnerability fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/vulnerabilities).

**Google Distributed Cloud (software only) for bare metal**

Google Distributed Cloud for bare metal 1.32.500-gke.48 is now available for
[download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/downloads).
To upgrade, see [Upgrade\
clusters](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade).
Google Distributed Cloud for bare metal 1.32.500-gke.48 runs on Kubernetes
v1.32.8-gke.500.

After a release, it takes approximately 7 to 14 days for the version to become
available for installations or upgrades with the [GKE On-Prem API\
clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/installing/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

If you use a third-party storage vendor, check the [Ready storage\
partners](https://docs.cloud.google.com/anthos/docs/resources/partner-storage)
document to make sure the storage vendor has already passed the qualification
for this release of Google Distributed Cloud for bare metal.

The following issues were fixed in 1.32.500-gke.48:

- Fixed an issue where the cluster restore process leaves the Kubelet
certificate files as regular files instead of symbolic links, preventing
certificate rotation.

- This patch release doesn't include new [fixes for specific, externally-cited\
vulnerabilities](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities).


For information about the latest known issues, see [Google Distributed Cloud for\
bare metal known\
issues](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/troubleshooting/known-issues)
in the Troubleshooting section.

**Media CDN**

You can use Autonomous System Numbers (ASN) based rules from Cloud Armor for Media CDN. ASN-based rules allow you to create security policies that specifically permit or deny traffic based on the ASN of the client requesting your content. This feature is **Generally Available**.

For more information, see [Google Cloud Armor support](https://docs.cloud.google.com/media-cdn/docs/overview#armor-support).

You can use Network Threat Intelligence (NTI) from Cloud Armor in Edge Security Policies for Media CDN edge cache services for Enterprise users. NTI helps identify and block requests originating from known malicious IP addresses and networks. This feature is **Generally Available**.

For an example, see [Example: Block traffic from known malicious IPs](https://cloud.google.com/media-cdn/docs/security-policies#example-block-malicious-using-NTI).

For more information, see [Google Cloud Armor support](https://docs.cloud.google.com/media-cdn/docs/overview#armor-support).

**NetApp Volumes**

Google Cloud NetApp Volumes now supports the FlexCache feature in allow-listed General Availability (GA) for the Premium and Extreme service levels. For more information, see [FlexCache](https://cloud.google.com/netapp/volumes/docs/discover/features#flexcache).

## September 23, 2025

**Agent Assist**

Agent Assist offers a bidirectional API for next-generation audio and multi-modal experiences in both Conversational Agents and Agent Assist. The [`BiDiStreamingAnalyzeContent` API](https://cloud.google.com/agent-assist/docs/bidi-stream-api) facilitates the streaming of audio data and returns either transcripts or human agent suggestions to you.

**AlloyDB for PostgreSQL**

You can now provision, manage, and query your databases using the [dedicated Gemini CLI extensions for AlloyDB](https://docs.cloud.google.com/alloydb/docs/connect-ide-using-mcp-toolbox#connect-alloydb-gemini-cli-extension). The extensions provide full lifecycle control of your database - from provisioning instances to exploring schemas and troubleshooting issues. This feature is available in beta.

**Artifact Registry**

Layer-based scanning for Artifact Analysis is in [Preview](https://cloud.google.com/products#product-launch-stages). You can view vulnerability metadata for a specific layer of your image digest in the Google Cloud Console and in the GCloud CLI. For more information, see the following topics:

**Google Cloud Console**:

- [View layer metadata for Go images](https://cloud.google.com/artifact-analysis/docs/scan-go-automatically#layer)
- [View layer metadata for Java images](https://cloud.google.com/artifact-analysis/docs/scan-java-automatically#layer)
- [View layer metadata for Node.js images](https://cloud.google.com/artifact-analysis/docs/scan-nodejs-automatically#layer)
- [View layer metadata for Python images](https://cloud.google.com/artifact-analysis/docs/scan-python-automatically#layer)

**GCloud CLI**

- [View layer metadata for Go images](https://cloud.google.com/artifact-analysis/docs/scan-go-automatically#layer-gcloud)
- [View layer metadata for Java images](https://cloud.google.com/artifact-analysis/docs/scan-java-automatically#layer-gcloud)
- [View layer metadata for Node.js images](https://cloud.google.com/artifact-analysis/docs/scan-nodejs-automatically#layer-gcloud)
- [View layer metadata for Python images](https://cloud.google.com/artifact-analysis/docs/scan-python-automatically#layer-gcloud)

**Cloud Key Management Service**

Cloud KMS now supports key encapsulation mechanisms (KEMs) for sharing secrets in Preview. KEMs are designed to be resistant to post-quantum attacks. You can use the following KEM algorithms:

- `ML_KEM_768`
- `ML_KEM_1024`
- `KEM_XWING`

For more information about key encapsulation mechanisms, see [Key encapsulation mechanisms](https://docs.cloud.google.com/kms/docs/key-encapsulation-mechanisms). To learn how to use key encapsulation mechanisms to share secrets, see [Encapsulate and decapsulate using KEMs](https://docs.cloud.google.com/kms/docs/encapsulate-decapsulate).

**Cloud NAT**

Cloud NAT gateways for Public NAT support [source-based NAT rules](https://cloud.google.com/nat/docs/nat-rules-overview) for IPv4 addresses. This feature is available in **Preview**.

**Cloud NGFW**

You can use the URL filtering service to filter your workload traffic by using domain and Server Name Indication (SNI) information available in the egress HTTP(S) messages. For more information, see [URL filtering service overview](https://docs.cloud.google.com/firewall/docs/about-url-filtering). This feature is available in **Preview**.

**Cloud Run**

You can specify mount options when you configure Cloud Storage volume mounts for Cloud Run [services](https://docs.cloud.google.com/run/docs/configuring/services/cloud-storage-volume-mounts), [jobs](https://docs.cloud.google.com/run/docs/configuring/jobs/cloud-storage-volume-mounts), and [worker pools](https://docs.cloud.google.com/run/docs/configuring/workerpools/cloud-storage-volume-mounts). (GA)

**Cloud SQL for MySQL**

You can now provision, manage and query your databases using the dedicated Gemini CLI extension for Cloud SQL for MySQL. The extension provides full lifecycle control of your database—from provisioning instances, to exploring schemas and troubleshooting issues—from your command-line interface.

For more information, see [Use Cloud SQL for MySQL with MCP, Gemini CLI, and other agents](https://cloud.google.com/sql/docs/mysql/pre-built-tools-with-mcp-toolbox).

You can now retain point-in-time recovery (PITR) logs for an instance after its deletion for a specified retention period. These logs can be used to restore the deleted instance to a specific point in time. For more information, see [Restore a deleted instance using PITR](https://cloud.google.com/sql/docs/mysql/backup-recovery/restore#deleted-instance).

**Cloud SQL for PostgreSQL**

You can now provision, manage and query your databases using the dedicated Gemini CLI extension for Cloud SQL for PostgreSQL. The extension provides full lifecycle control of your database—from provisioning instances, to exploring schemas and troubleshooting issues—from your command-line interface.

For more information, see [Use Cloud SQL for PostgreSQL with MCP, Gemini CLI, and other agents](https://cloud.google.com/sql/docs/postgres/pre-built-tools-with-mcp-toolbox).

You can now retain point-in-time recovery (PITR) logs for an instance after its deletion for a specified retention period. These logs can be used to restore the deleted instance to a specific point in time. For more information, see [Restore a deleted instance using PITR](https://cloud.google.com/sql/docs/postgres/backup-recovery/restore#deleted-instance).

**Cloud SQL for SQL Server**

You can now provision, manage and query your databases using the dedicated Gemini CLI extension for Cloud SQL for SQL Server. The extension provides full lifecycle control of your database—from provisioning instances, to exploring schemas and troubleshooting issues—from your command-line interface.

For more information, see [Use Cloud SQL for SQL Server with MCP, Gemini CLI, and other agents](https://cloud.google.com/sql/docs/sqlserver/pre-built-tools-with-mcp-toolbox).

You can now retain point-in-time recovery (PITR) logs for an instance after its deletion for a specified retention period. These logs can be used to restore the deleted instance to a specific point in time. For more information, see [Restore a deleted instance using PITR](https://cloud.google.com/sql/docs/sqlserver/backup-recovery/restore#deleted-instance).

**Cloud Service Mesh**

**1.27.1-asm.2 is now available for in-cluster Cloud Service Mesh.**

You can now download 1.27.1-asm.2 for in-cluster Cloud Service Mesh. It includes the features of [Istio 1.27.1](https://istio.io/latest/news/releases/1.27.x/announcing-1.27/) subject to the list of [supported features](https://cloud.google.com/service-mesh/docs/supported-features-in-cluster).

The following environment variables and annotations are not supported:

- `ENVOY_STATUS_PORT_ENABLE_PROXY_PROTOCOL`
- `PILOT_DNS_CARES_UDP_MAX_QUERIES`
- `PILOT_IP_AUTOALLOCATE_IPV4_PREFIX` and `PILOT_IP_AUTOALLOCATE_IPV6_PREFIX`
- `sidecar.istio.io/bootstrapOverride`

For details on upgrading Cloud Service Mesh, see [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/docs/upgrade/upgrade). Cloud Service Mesh version 1.27.1-asm.2 uses Envoy v 1.35.3-dev.

**Dataplex**

You can now connect your Dataplex Universal Catalog instance to your favorite developer tools, such as the Gemini CLI and other IDEs. This integration enables AI-driven data discovery and asset management directly within your development environment. For more information, see [Use Dataplex Universal Catalog with MCP, Gemini, and other agents](https://docs.cloud.google.com/dataplex/docs/pre-built-tools-with-mcp-toolbox).

**Datastream**

Datastream support for MongoDB as a source is now [generally available (GA)](https://cloud.google.com/products/#product-launch-stages). For more information, see [the documentation](https://docs.cloud.google.com/datastream/docs/sources-mongodb).

**Document AI**

[Custom classifier](https://docs.cloud.google.com/document-ai/docs/custom-classifier)
model [`pretrained-classifier-v1.5-2025-08-05`](https://docs.cloud.google.com/document-ai/docs/custom-classifier#models)
powered by Gemini 2.5 Flash is in [Preview](https://cloud.google.com/products/#product-launch-stages). It has ML processing available for US and EU regions, a
maximum page limit of [30](https://docs.cloud.google.com/document-ai/limits#classification_processors) pages,
and processing requests of [120](https://docs.cloud.google.com/document-ai/quotas#service_tiers) pages per minute.

Unlike the prior custom classifier, which used classical
machine learning, this version features a new platform. It accommodates:

- High accuracy immediately, based on the document classes you define.
- Few-shot learning to further improve accuracy.
- Use of descriptions when labeling for more context and insight for document classes.
- More accurate results with the same training dataset on the fine-tuned generative AI model, compared to the trained version.
- Autolabeling documents for fine-tuning and evaluation.
- Generative AI to fine-tune and heighten accuracy.

For more information on processor versions, see [Managing processor\
versions](https://docs.cloud.google.com/document-ai/docs/manage-processor-versions).

**Firestore**

You can now query your databases and update data using the [dedicated Gemini CLI extension for Firestore](https://docs.cloud.google.com/firestore/native/docs/connect-ide-using-mcp-toolbox#about-gemini-cli-extension). This feature is available in beta.

**Gemini Enterprise**

**Google Agentspace: Change in ACLs for incidents in ServiceNow**

The access-control list (ACL) behavior for ServiceNow incidents has significantly changed, from too permissive to least-privilege behavior. This change drastically reduces the possibility of data leaks, but might be too restrictive for your needs.

For more information about ServiceNow, see [Connect ServiceNow](https://cloud.google.com/agentspace/docs/connect-servicenow) and [Add ServiceNow actions](https://cloud.google.com/agentspace/docs/assistant-actions-servicenow).

**Generative AI on Vertex AI**

**Gemini 2.5 Flash with Live API Native Audio Preview**

[**Gemini 2.5 Flash with Live API Native Audio**](https://docs.cloud.google.com/release-notes/cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash) ( `gemini-live-2.5-flash-preview-native-audio-09-2025`) is available in [Preview](https://cloud.google.com/products#product-launch-stages). A single, unified model processes audio input and generates audio output directly, eliminating separate text-to-speech/speech-to-text conversions. This results in-low latency, high-quality, and incredibly human-like conversations. New features and capabilities include:

- **Improved Barge-in:** Interrupt Gemini more naturally and reliably, even in loud and noisy environments.

- **Robust Function Calling:** We've improved the triggering rate, allowing Gemini to successfully execute the functions you define with greater precision.

- **Accurate Transcription:** The accuracy of audio-to-text transcription has been significantly enhanced.

- **Seamless Multilingual Support:** Speak to Gemini in multiple languages, and it will effortlessly switch between them without any pre-configuration. Language is no longer a barrier!

- **Enhanced Audio Quality:** Experience a dramatically improved audio quality that truly feels like speaking with a person.

- **Proactive Audio:** Define Gemini's expertise and set conditions for when it should respond. Gemini can act as a "silent listener," only chiming in when the conversation touches upon its designated area of expertise.

- **Affective Dialog:** Gemini can adapt and adjust its generated voice to match the emotional tone of the speaker, creating more empathetic and natural interactions.


[Watch our comprehensive demo](https://youtu.be/ZsB33Tr-P3c) to see these features in action, including seamless language switching, expert mode, emotionally aware responses, memory recall, and interactive screen sharing for engineering tasks – all demonstrated directly within Vertex AI Studio without writing a single line of code!

**Google Kubernetes Engine**

The following metrics are now only billed through Cloud Monitoring. If you were using any of these features through GKE Enterprise, your billing is automatically transitioned to the Cloud Monitoring SKU.

These metrics use [Google Cloud Managed Service for Prometheus](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus) to load metrics into Cloud Monitoring. The Cloud Monitoring charges for the ingestion of these metrics are based on the number of samples ingested. For more information, see [Cloud Monitoring pricing](https://docs.cloud.google.com/stackdriver/pricing#monitoring-pricing-summary).

- [Control Plane Metrics](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/control-plane-metrics)
- [Kube State Metrics](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/kube-state-metrics)
- [cAdvisor/Kubelet Metrics](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cadvisor-kubelet-metrics)
- [Config Sync Metrics](https://docs.cloud.google.com/kubernetes-engine/enterprise/config-sync/docs/how-to/monitoring-config-sync)
- [Policy Controller Metrics](https://docs.cloud.google.com/kubernetes-engine/enterprise/policy-controller/docs/how-to/policy-controller-metrics)

**Google SecOps SIEM**

**Transport-layer migration for third-party API feeds**

Google SecOps is migrating the transport layer for third-party API feeds to a new platform to improve performance and reliability. This migration will be completed in phases and is expected to finish by the end of October 2025. The migration should not impact any existing or new, third-party API feeds. If you experience any unexpected issues with your feeds during the migration, contact your Google SecOps representative.

**Looker**

You can now [connect to your Looker instance with the Gemini CLI](https://cloud.google.com/looker/docs/connect-ide-to-looker-using-mcp-toolbox) using a dedicated [Gemini extension](https://github.com/gemini-cli-extensions/looker). The Gemini extension can run queries, create Looks and dashboards, and retrieve elements of your LookML models.

**Managed Lustre**

Google Cloud Managed Lustre now supports file system quotas, allowing you to set limits on the amount of disk space and the number of files that users, groups, or projects can consume within your file system.

For details, see [File system quotas](https://cloud.google.com/managed-lustre/docs/file-system-quotas) in the Managed Lustre documentation.

**Oracle Database@Google Cloud**

Oracle Database@Google Cloud supports Exadata Database Service on Exascale Infrastructure, which lets you [create and manage Exascale VM Clusters and Exascale Storage Vaults](https://docs.cloud.google.com/oracle/database/docs/create-exascale-clusters). This feature is [generally available (GA)](https://cloud.google.com/products#product-launch-stages).

**Security Command Center**

[Bulk export findings to BigQuery](https://docs.cloud.google.com/security-command-center/docs/bulk-exports-to-big-query)
is available in [General Availability](https://cloud.google.com/products#product-launch-stages).
Bulk exports are supported for organizations, projects, and folders.

The upgraded model for the prompt injection and jailbreak detection filter is
available in EU multi-region. This model has improved detection rates across several
attack vectors, including the following:

- Do Anything Now prompts
- System instruction manipulation
- Unauthorized action execution
- Sensitive information retrieval

**Spanner**

You can now use [read lease](https://cloud.google.com/spanner/docs/read-lease) regions to reduce latency for strong reads in multi-region or dual-region instances. Read leases use designated non-leader, read-write or read-only regions to serve strong reads locally, eliminating the network round trip to the leader region that is typically required. This feature is [generally available](https://cloud.google.com/products/#product-launch-stages) (GA).

You can now use the dedicated [Gemini CLI extension for Spanner](https://cloud.google.com/spanner/docs/pre-built-tools-with-mcp-toolbox) to execute SQL statements and query your Spanner instance using natural language controls.

**VPC Service Controls**

[General availability](https://cloud.google.com/products#product-launch-stages) support for the following integration:

- [Telemetry API](https://cloud.google.com/vpc-service-controls/docs/supported-products#table_telemetry)

[General availability](https://cloud.google.com/products#product-launch-stages) support for the following integration:

- [Google Cloud Managed Service for Apache Kafka](https://cloud.google.com/vpc-service-controls/docs/supported-products#table_managed_kafka)

**Virtual Private Cloud**

Service producers can publish services that are hosted on [cross-region internal Application Load Balancers](https://cloud.google.com/load-balancing/docs/l7-internal). This feature is available in **General Availability**. For more information, see [Publish services by using Private Service Connect](https://cloud.google.com/vpc/docs/configure-private-service-connect-producer).

## September 22, 2025

**AlloyDB for PostgreSQL**

The available memory metric now accurately reflects the memory available to
AlloyDB by taking into consideration usable memory from the OS page cache. This
improvement can lead to a lower value of the metric, which you might notice
when you update your version to PG 17 or later. This feature is generally
available ( [GA](https://cloud.google.com/products#product-launch-stages))
and is available for AlloyDB for PostgreSQL version 17 and later. For more information,
see [System insights metrics reference](https://cloud.google.com/alloydb/docs/reference/system-insights-metrics).

Database server compatibility with PostgreSQL version 17 is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)). You can [create AlloyDB clusters](https://cloud.google.com/alloydb/docs/cluster-create#procedure) with PostgreSQL 17 compatibility.

**BigQuery**

You can now run federated queries against [PostgreSQL dialect databases in Spanner](https://docs.cloud.google.com/spanner/docs/reference/postgresql/overview) using [BigQuery external datasets](https://docs.cloud.google.com/bigquery/docs/spanner-external-datasets) with GoogleSQL; this includes [cross-region federated queries](https://cloud.google.com/bigquery/docs/spanner-federated-queries#cross_region_queries). This feature is [generally available](https://cloud.google.com/products/#product-launch-stages) (GA).

### Python

#### [3.38.0](https://github.com/googleapis/python-bigquery/compare/v3.37.0...v3.38.0) (2025-09-15)

##### Features

- Add additional query stats ( [#2270](https://github.com/googleapis/python-bigquery/issues/2270)) ( [7b1b718](https://github.com/googleapis/python-bigquery/commit/7b1b718123afd80c0f68212946e4179bcd6db67f))

**Cloud Logging**

Cloud Logging has removed the quota for write requests per minute, which has been replaced by volume-based regional quotas. We've also removed the references to August dates for the removal of the old quota from the public documentation. For more information, see [Logging API quotas and limits](https://cloud.google.com/logging/quotas#api-limits).

**Cloud Storage**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [storage/internal/apiv2](https://github.com/googleapis/google-cloud-go/tree/main/storage/internal/apiv2)

#### [1.56.2](https://github.com/googleapis/google-cloud-go/compare/storage/v1.56.1...storage/v1.56.2) (2025-09-15)

##### Bug Fixes

- **storage:** Free buffers in Bidi Reader ( [#12839](https://github.com/googleapis/google-cloud-go/issues/12839)) ( [10c8fac](https://github.com/googleapis/google-cloud-go/commit/10c8faccc2dae2a8177ff30ab16d67413df9f536))

### Python

### Changes for [google-cloud-storage](https://github.com/googleapis/python-storage)

#### [3.4.0](https://github.com/googleapis/python-storage/compare/v3.3.1...v3.4.0) (2025-09-15)

##### Features

- **experimental:** Add async grpc client ( [#1537](https://github.com/googleapis/python-storage/issues/1537)) ( [ac57b8d](https://github.com/googleapis/python-storage/commit/ac57b8d819a49aef0ed0cb5bb630bf11012f43e3))
- **experimental:** Add grpc client ( [#1533](https://github.com/googleapis/python-storage/issues/1533)) ( [5674587](https://github.com/googleapis/python-storage/commit/5674587f2aa347ec2787f2bc1e847eaa294bc1ca))

##### Bug Fixes

- GAPIC generation failed with 'Directory not empty' ( [#1542](https://github.com/googleapis/python-storage/issues/1542)) ( [c80d820](https://github.com/googleapis/python-storage/commit/c80d8207a8661b84c56cd66bb34de7b5704675b8))

**Compute Engine**

**Generally available**: You can create and use Flex-start VMs. Flex-start VMs are virtual machine (VM) instances that can run for up to seven days, and that use the flex-start provisioning model. This model provisions resources from a secure pool of capacity, increasing your chances of obtaining high-demand resources like GPUs. These features make Flex-start VMs suitable for short-duration workloads that can start at any time, such as the following:

- Small model pre-training
- Model fine-tuning
- High performance computing (HPC) simulation
- Batch inference

You can create standalone Flex-start VMs, or add Flex-start VMs all at once to a managed instance group (MIG) by using resize requests. Based on the machine type that your Flex-start VMs use, you get discounts for vCPUs, memory, and any attached GPUs.

For more information, see [About Flex-start VMs](https://docs.cloud.google.com/compute/docs/instances/about-flex-start-vms).

**Config Connector**

Config Connector version 1.135.0 is now available.

New Beta Resources (Direct Reconciler):

- `AssetSavedQuery`
- `PubSubSnapshot`

Modified Beta Reconciliation:
We migrated the following resources from the Terraform-based or DCL-based controller to the new Direct Controller.

- `VMWareEngineExternalAddress`

New Fields:

- `AlloyDBCluster`
 - Added `spec.databaseVersion` field

Bug Fixes:

- [PR#5009](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/5009)
Fix the nil pointer dereference error in AlloyDB direct controller

**Generative AI on Vertex AI**

[DeepSeek-V3.1-Terminus](https://console.cloud.google.com/vertex-ai/publishers/deepseek-ai/model-garden/deepseek-v3-1;publisherModelVersion=deepseek-v3-1-terminus) is available through Model Garden.

**Google Cloud Architecture Center**

[Design storage for AI and ML workloads in Google Cloud](https://cloud.google.com/architecture/ai-ml/storage-for-ai-ml): Updated storage recommendations for training and serving workflows. Revised the scaling capacity and performance tiers for Managed Lustre.

[Design an optimal storage strategy for your cloud workload](https://cloud.google.com/architecture/storage-advisor): Revised the scaling capacity and performance tiers for Managed Lustre.

**Security Command Center**

[Graph search](https://docs.cloud.google.com/security-command-center/docs/graph-search) lets you explore the security graph
using custom queries. This product is available in [Preview](https://cloud.google.com/products#product-launch-stages)
in the Security Command Center Enterprise tier.

**Sensitive Data Protection**

The `DOCUMENT_TYPE/FINANCE/INVOICE` and `DOCUMENT_TYPE/MEDICAL/RECORD` infoType detectors are available in `global` and the `asia`, `europe`, and `us` multi-regions. For more information about all infoTypes, see [InfoType detector reference](https://cloud.google.com/sensitive-data-protection/docs/infotypes-reference).

**Spanner**

You can now run federated queries against [PostgreSQL dialect databases in Spanner](https://cloud.google.com/spanner/docs/reference/postgresql/overview) using [BigQuery external datasets](https://cloud.google.com/bigquery/docs/spanner-external-datasets) using GoogleSQL; this includes [cross-region federated queries](https://cloud.google.com/bigquery/docs/spanner-federated-queries#cross_region_queries). This feature is [generally available](https://cloud.google.com/products/#product-launch-stages) (GA).

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Python

### Changes for [google-cloud-spanner](https://github.com/googleapis/python-spanner)

#### [3.58.0](https://github.com/googleapis/python-spanner/compare/v3.57.0...v3.58.0) (2025-09-10)

##### Features

- **spanner:** Support setting read lock mode ( [#1404](https://github.com/googleapis/python-spanner/issues/1404)) ( [ee24c6e](https://github.com/googleapis/python-spanner/commit/ee24c6ee2643bc74d52e9f0a924b80a830fa2697))

##### Dependencies

- Remove Python 3.7 and 3.8 as supported runtimes ( [#1395](https://github.com/googleapis/python-spanner/issues/1395)) ( [fc93792](https://github.com/googleapis/python-spanner/commit/fc9379232224f56d29d2e36559a756c05a5478ff))

**Vertex AI**

[DeepSeek-V3.1-Terminus](https://console.cloud.google.com/vertex-ai/publishers/deepseek-ai/model-garden/deepseek-v3-1;publisherModelVersion=deepseek-v3-1-terminus) is available through Model Garden.

## September 19, 2025

**Apigee Advanced API Security**

On September 19, 2025 we released an updated version of Advanced API Security

**Note:** Rollouts of this release to production instances will begin within two business days and may take four or more business days to complete across all Google Cloud zones. Your instances may not have the feature available until the rollout is complete.

**New security actions status icons and "expired" note in the security actions UI**

This release adds security status icons to the Apigee UI to make it easier to see, at a glance, whether a security action is enabled, disabled, or paused, and an "expired" note when an action is expired.

The status icons display next to the action's status in the security actions list and in the security action details page.

For information on security actions and security action statuses, see the [Security Actions customer documentation](https://docs.cloud.google.com/apigee/docs/api-security/security-actions).

**Apigee UI**

On September 19, 2025, we released an updated version of the Apigee UI.

| Bug ID | Description |
| --- | --- |
| 444579842 | **Fixed browser hang issue when uploading large bundles**. Fixed an issue where the browser would hang when creating a new proxy or proxy revision from a large uploaded zip bundle. |

**Cluster Toolkit**

Cluster Toolkit release version v1.67.0 is available. This release
introduces additional support for aarch64-based architecture, as well as other
minor changes. For more information about this release, see the [Release\
Announcement on\
GitHub](https://github.com/GoogleCloudPlatform/cluster-toolkit/discussions/4674).

**Cortex Framework**

- **1-Click Deployer**: 1-Click deployer now deploys the
[Sustainability](https://docs.cloud.google.com/cortex/docs/dun-and-bradstreet) module when SAP ECC or S/4 is selected.
- **SAP**:
 - The CDC script now considers the `L` flag alongside `I` and `U` when
 determining which records are updated in the raw dataset. This is to account
 for situations where the pipeline is somehow re-configured after data load,
 but the CDC dataset can still be reused to avoid re-processing existing data.
 - Column names in `StockInHand` views (ECC and S/4) for `MATNR` and
 `WERKS` have been aligned with other views to be `MaterialNumber_MATNR`
 and `Plant_WERKS`. Previous column names `ArticleNumber_MATNR` and
 `Site_WERKS` still exist for compatibility reasons, but will be removed in
 a future release. Customers are advised to change their upstream consumption assets accordingly.
 - Column names in `SalesOrders_V2` views (ECC and S/4) for `ERDAT` and
 `ERZET` have been aligned to new names `SalesDocumentCreationDate_ERDAT`,
 `SalesOrderItemCreationDate_ERDAT`, `SalesOrderCreationTime_ERZET` and
 `SalesDocumentItemCreationTime_ERZET` to account for the correct
 granularity of their source table (either `VBAP` or `VBAK`) . Previous
 column names `CreationDate_ERDAT` and `CreationTime_ERZET` still exist for
 compatibility reasons, but will eventually be removed in a future release.
 Customers are advised to change their upstream consumption assets
 accordingly. Also, Sales Order Item level calendar dimensions are now added
 by default.
 - Column names in `Deliveries` view for `VGBEL`, `VGPOS`, and `XBLNR` are
 updated to `InternalReferenceDocumentNumber_VGBEL`,
 `InternalReferenceDocumentItem_VGPOS` `ExternalReferenceDocumentNumber_XBLNR`
 for more clarity. Previous column names `SalesOrderNumber_VGBEL`,
 `SalesOrderItem_VGPOS`, and `ReferenceDocumentNumber_XBLNR` still exist for
 compatibility reasons, but will eventually be removed in a future release.
 Customers are advised to change their upstream consumption assets
 accordingly.
 - Sales Order Item level calendar dimensions are now added by default.
 - In `AccountingDocuments` view as well as the downstream
 `AccountingDocumentsReceivables` views, `DoubtfulReceivables`, and
 `DaysInArrear` metrics are now positive instead of negative to align with
 [official SAP guidelines](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/39a73b581aee2160e10000000a44147b.html).
 - `SalesFulfillment` and `SalesFulfillment_PerOrder` views are updated
 to use `SalesOrders_V2` instead of `SalesOrders` view as their upstream
 source for both ECC and S/4. The view signatures are unchanged.
 - ERD for both [ECC](https://docs.cloud.google.com/cortex/docs/operational-sap#sap-ecc) and
 [S/4](https://docs.cloud.google.com/cortex/docs/operational-sap#sap-s4-hana) have been cleaned up and
 updated based on the latest changes.
- **Marketing**: Cortex for Meridian reporting views adapted to TikTok, Meta,
and YouTube (DV360) to focus on top of the funnel marketing campaigns. Search
Ads data is skipped from aggregates as higher quality data is now available from
Marketing Mix Modeling (MMM) Data Platform.

- **SAP**:
 - `Qty` field data type in `StockInHand` views (ECC and S/4) has been
 changed from `STRING` to `NUMERIC`.
 - Currency conversion and currency decimal shift in `PurchaseDocuments_Flow`
 views (ECC and S/4) now align with the logic implemented in all other SAP
 reporting views.
 - Fixed incorrect GR quantity caused by an incorrect `JOIN` condition.
 - Removed an excessive `LEFT JOIN` in the Unit of Measure Function and View
 Utility code to avoid possible duplicate rows.
 - Cleaned up unnecessary date casting and `ORDER BY` clauses in some views
 to improve performance.
- **Salesforce (SFDC):**
 - Currency conversion logic is now updated to account for possible source
 currency fields that are not corporate currency in the objects
 (for example, `Opportunities`).
 - Updated ERD to include proper linkage to calendar dimension.

- **SAP**: The views `GLDocumentsHdr` and `RegionsMD` are now removed as
they are no longer relevant.

- **Oracle** builds may time out when using a private worker pool created
with default parameters.

### Release 6.3.2

**Sensitive Data Protection**

When you inspect a BigQuery table for sensitive data, you can send the inspection findings to Dataplex Universal Catalog. For more information, see [Send inspection results to Dataplex Universal Catalog as aspects](https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects-inspection-job).

## September 18, 2025

**Anthos Config Management**

Addressed multiple Common Vulnerabilities and Exposures (CVEs) by updating dependencies.

Upgraded the Open Telemetry image from v0.118.0 to v0.119.0 to pick up vulnerability fixes. To understand the changes in each release, review the full changelog for [opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/CHANGELOG.md).

**Apigee Advanced API Security**

On September 18, 2025 we released an updated version of Advanced API Security

**Note:** Rollouts of this release to production instances will begin within two business days and may take four or more business days to complete across all Google Cloud zones. Your instances may not have the feature available until the rollout is complete.

**Improvements to the Abuse Detection incident model**

This release includes improvements to the incident model, including lower noise and higher accuracy for abuse detection incidents.

**Note: This feature is not currently available to customers with VPC-SC enabled.**

For information on abuse detection incidents, see the [Abuse Detection customer documentation](https://docs.cloud.google.com/apigee/docs/api-security/abuse-detection#incidents).

**Buildpacks**

Ubuntu 24 builder with the `google-24` stack is available for Google Cloud's Buildpacks. For more information, see [Builders](https://cloud.google.com/docs/buildpacks/builders) and [Use a specific builder](https://cloud.google.com/docs/buildpacks/use-a-specific-builder).

**Compute Engine**

Version `20250918.01` of the guest agent is now available. This guest agent
version introduces the plugin-based architecture to the following Debian and
Enterprise Linux 10 operating systems:

- Red Hat Enterprise Linux (RHEL) 10
- Rocky Linux 10
- CentOS Stream 10
- Debian 13

For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

Version `20250918.01` includes the following fixes for issues found in
plugin-based architecture. For more information about the plugin-based
architecture, see [Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

- Corrects an issue in the OS Login module that was incorrectly writing `perm_denied=die` [PAM](https://en.wikipedia.org/wiki/Pluggable_Authentication_Module) module
configuration when two-factor authentication isn't enabled.
- Fixes an issue in the metadata-based SSH module where re-adding a user didn't
add the user to the sudoers group.

**Generative AI on Vertex AI**

**Grounding with Google Maps**

Grounding with Google Maps has implemented the following changes:

- Removed the following fields from the API response:
 - `grounding_chunk.maps.text`
 - `grounding_chunk.maps.place_answer_sources.review_snippets.author_attribution`
 - `grounding_chunk.maps.place_answer_sources.flag_content_uri`
 - `grounding_chunk.maps.place_answer_sources.review_snippets.flag_content_uri`
- The widget context token is only returned when the optional `widget_token_enable` input flag is set.

To learn more, see [Grounding with Google Maps](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/grounding/grounding-with-google-maps).

**Google Kubernetes Engine**

#### (2025-R39) Version updates

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2564000
 - 1.28.15-gke.2630000
 - 1.29.15-gke.1773000
 - 1.29.15-gke.1851000
 - 1.30.14-gke.1059000
 - 1.31.12-gke.1060000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R39) Version updates

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.14-gke.1011000
 - 1.31.12-gke.1060000
 - 1.32.7-gke.1079000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R39) Version updates

- Version [1.34.0-gke.1662000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - [1.34.0-gke.2011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1130000
 - 1.31.12-gke.1060000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1108000
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
 - 1.34.0-gke.1477000
 - 1.34.0-gke.1497000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.34 to version [1.34.0-gke.1662000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) with this release.

#### (2025-R39) Version updates

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1059000
 - 1.31.12-gke.1060000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R39) Version updates

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1011000
 - 1.32.7-gke.1079000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.

#### (2025-R39) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- Version [1.34.0-gke.1662000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - [1.34.0-gke.2011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1130000
 - 1.31.12-gke.1060000
 - 1.31.12-gke.1083000
 - 1.32.8-gke.1108000
 - 1.32.8-gke.1134000
 - 1.33.4-gke.1172000
 - 1.34.0-gke.1477000
 - 1.34.0-gke.1497000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.34 to version [1.34.0-gke.1662000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) with this release.

### Regular channel

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1059000
 - 1.31.12-gke.1060000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Stable channel

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Stable channel:
 - 1.30.14-gke.1011000
 - 1.32.7-gke.1079000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.

### Extended channel

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2564000
 - 1.28.15-gke.2630000
 - 1.29.15-gke.1773000
 - 1.29.15-gke.1851000
 - 1.30.14-gke.1059000
 - 1.31.12-gke.1060000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### No channel

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2697000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1936000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1267000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1220000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.9-gke.1010000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1329)
 - [1.33.4-gke.1350000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.14-gke.1011000
 - 1.31.12-gke.1060000
 - 1.32.7-gke.1079000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

**Guest Environment**

Version `20250918.01` of the guest agent is now available. This guest agent
version introduces the plugin-based architecture to the following Debian and
Enterprise Linux 10 operating systems:

- Red Hat Enterprise Linux (RHEL) 10
- Rocky Linux 10
- CentOS Stream 10
- Debian 13

For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

Version `20250918.01` includes the following fixes for issues found in
plugin-based architecture. For more information about the plugin-based
architecture, see [Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

- Corrects an issue in the OS Login module that was incorrectly writing `perm_denied=die` [PAM](https://en.wikipedia.org/wiki/Pluggable_Authentication_Module) module
configuration when two-factor authentication isn't enabled.
- Fixes an issue in the metadata-based SSH module where re-adding a user didn't
add the user to the sudoers group.

**Organization Policy**

Select Cloud Load Balancing resources let you use custom constraints to define your own restrictions on Google Cloud services. To learn which load balancing resources support custom constraints and to view sample use cases, see [Manage Cloud Load Balancing resources using custom constraints](https://cloud.google.com/load-balancing/docs/custom-constraints).

This feature is available in **General Availability**.

**Resource Manager**

Select Cloud Load Balancing resources let you use custom constraints to define your own restrictions on Google Cloud services. To learn which load balancing resources support custom constraints and to view sample use cases, see [Manage Cloud Load Balancing resources using custom constraints](https://cloud.google.com/load-balancing/docs/custom-constraints).

This feature is available in **General Availability**.

**VPC Service Controls**

[General availability](https://cloud.google.com/products#product-launch-stages) support for the following integration:

- [Personalized Service Health](https://cloud.google.com/vpc-service-controls/docs/supported-products#table_service_health)

## September 17, 2025

**Cloud Load Balancing**

A security fix was made which changes the behavior of requests and responses sent with the `Transfer-Encoding: Chunked` header to be more RFC 9112 compliant. The [RFC states](https://datatracker.ietf.org/doc/html/rfc9112#name-chunked-transfer-coding) that both the `chunked_body` and the `last-chunk` fields must end in `CRLF`. This is now enforced.

**Cloud SQL for PostgreSQL**

The rollout of the following minor version upgrades is complete:

**Minor versions**

- 13.21 is upgraded to 13.22.
- 14.18 is upgraded to 14.19.
- 15.13 is upgraded to 15.14.
- 16.9 is upgraded to 16.10.
- 17.5 is upgraded to 17.6.

Cloud SQL for PostgreSQL adds support for the following extensions:

**Extensions**

- `plpgsql_check 2.8` is available for PostgreSQL version 14 and later.
- `roaringbitmap 0.5` is available for PostgreSQL version 12 and later.

To use these minor versions and the new extensions, update your instance to `[PostgreSQL version].R20250727.00_23`.

If you use a maintenance window, then the updates to the minor, extension, and plugin versions happen according to the timeframe that you set in the window. Otherwise, the updates occur within the next few weeks.

For more information on checking your maintenance version, see [Self-service maintenance](https://cloud.google.com/sql/docs/postgres/self-service-maintenance). To find your maintenance window or to manage maintenance updates, see [Find and set maintenance windows](https://cloud.google.com/sql/docs/postgres/set-maintenance-window).

**Cloud Service Mesh**

The following rollouts have completed for managed Cloud Service Mesh:

- 1.21.5-asm.55 has rolled out to the rapid release channel.
- 1.20.8-asm.48 has rolled out to the regular release channel.
- 1.19.10-asm.48 has rolled out to the stable release channel.

While the managed data plane automatically updates Envoy Proxies by restarting workloads, you must manually restart any StatefulSets and Jobs.

**Cloud Storage**

The `bucket_attributes_view` and `bucket_attributes_latest_snapshot_view` tables in [Storage Insights datasets](https://cloud.google.com/storage/docs/insights/datasets) are updated with two new fields: `objectCount` and `totalSize`. `objectCount` reflects the total number of objects in the bucket and `totalSize` reflects the total size of the bucket in bytes. The tables are automatically updated with the new fields in all existing datasets and are included in all new dataset configurations.

**Compute Engine**

Compute Engine enforces limits to the total baseline performance that a project's Hyperdisk Balanced and Hyperdisk Balanced High Availability disks that are in the same zone can consume at the same time. The aggregate baseline performance limit is 50 GiB/s of throughput and 500,000 IOPS, and it only applies to baseline performance. For a detailed explanation, see [Concurrent consumption limits for baseline performance](https://docs.cloud.google.com/compute/docs/disks/hyperdisk-performance#baseline_consumption_limits).

**Contact Center AI Insights**

Conversational Insights offers the following subscriptions:

- **Standard edition** provides a suite of tools to analyze customer service conversations.
- **Enterprise edition** includes the standard edition tools and Quality AI.
- **Standalone Quality AI** provides only automated evaluation tools.

[Pricing](https://cloud.google.com/contact-center/insights/docs/pricing) is based on how you interact with your customers:

- **Chat** conversations are billed per message.
- **Voice** conversations are billed per minute.

**Google Cloud Architecture Center**

(New guide) [VPC Network Peering Cross-Cloud Network with NVAs and regional affinity](https://cloud.google.com/architecture/ccn-distributed-apps-design/ccn-nva-ra): Describes how to deploy network virtual appliances (NVAs) in a single-region Cross-Cloud Network architecture.

**Google Cloud Managed Service for Apache Kafka**

Managed Service for Apache Kafka now supports [Organization Policy Service custom constraints](https://docs.cloud.google.com/managed-service-for-apache-kafka/docs/custom-constraints). Custom constraints allow you to restrict specific operations on Managed Service for Apache Kafka resources.

**Google SecOps Marketplace**

**SentinelOneV2**: Version 41.0

- The following new action has been added:

 - **Update Alert**
- The following new connector has been added:

 - **SentinelOne - Alert Connector**
- A new predefined widget has been added to the following action:

 - **Update Alert**

**Google Threat Intelligence**: Version 4.0

- The following new action has been added:

 - **Set DTM Alert Analysis**

**Palo Alto Cortex XDR**: Version 18.0

- The following new actions have been added:

 - **Add Comment To Incident**

 - **Execute XQL Search**

 - **Get Incident Details**

**Google Threat Intelligence**: Version 4.0

- Updated the processing of the threat actor entity in the following action:

 - **Enrich Entities**
- Updated the predefined widget in the following actions:

(REGRESSIVE) The widget now works with GTI information. To see the changes, the widget must be re-added to the existing views in playbooks.

 - **Enrich Entities**

 - **Enrich IOCs**
- Added JSON samples to the following action:

 - **Enrich Entities**

**Trend Vision One**: Version 6.0

- Added support for Agent UUID in the following actions:

 - **Enrich Entities**

 - **Execute Custom Script**

 - **Isolate Endpoint**

 - **Unisolate Endpoint**

**Splunk**: Version 58.0

- Updated the alert processing logic in the following connector:

 - **Splunk ES - Notable Events Connector**

**Jira**: Version 48.0

- **Integration**: Updated the SDK version.

Added the ability to modify the `API Root` and `Login API Root` in the following integrations:

- **Azure Active Directory**: Version 18.0

- **Azure AD Identity Protection**: Version 7.0

- **Microsoft Teams**: Version 28.0


**Vertex AI**: Version 4.0

- **Integration**: Increased the default timeout for API requests.

**Microsoft Azure Sentinel**: Version 56.0

- Updated mapping for the `ScheduledAlert` event types in the following connector:

 - **Microsoft Azure Sentinel Incident Connector v2**

**Google SecOps SIEM**

**SentinelOneV2**: Version 41.0

- The following new action has been added:

 - **Update Alert**
- The following new connector has been added:

 - **SentinelOne - Alert Connector**
- A new predefined widget has been added to the following action:

 - **Update Alert**

**Google Threat Intelligence**: Version 4.0

- The following new action has been added:

 - **Set DTM Alert Analysis**

**Palo Alto Cortex XDR**: Version 18.0

- The following new actions have been added:

 - **Add Comment To Incident**

 - **Execute XQL Search**

 - **Get Incident Details**

**Google Threat Intelligence**: Version 4.0

- Updated the processing of the threat actor entity in the following action:

 - **Enrich Entities**
- Updated the predefined widget in the following actions:

(REGRESSIVE) The widget now works with GTI information. To see the changes, the widget must be re-added to the existing views in playbooks.

 - **Enrich Entities**

 - **Enrich IOCs**
- Added JSON samples to the following action:

 - **Enrich Entities**

**Trend Vision One**: Version 6.0

- Added support for Agent UUID in the following actions:

 - **Enrich Entities**

 - **Execute Custom Script**

 - **Isolate Endpoint**

 - **Unisolate Endpoint**

**Splunk**: Version 58.0

- Updated the alert processing logic in the following connector:

 - **Splunk ES - Notable Events Connector**

**Jira**: Version 48.0

- **Integration**: Updated the SDK version.

Added the ability to modify the `API Root` and `Login API Root` in the following integrations:

- **Azure Active Directory**: Version 18.0

- **Azure AD Identity Protection**: Version 7.0

- **Microsoft Teams**: Version 28.0


**Vertex AI**: Version 4.0

- **Integration**: Increased the default timeout for API requests.

**Microsoft Azure Sentinel**: Version 56.0

- Updated mapping for the `ScheduledAlert` event types in the following connector:

 - **Microsoft Azure Sentinel Incident Connector v2**

**Google SecOps SOAR**

**SentinelOneV2**: Version 41.0

- The following new action has been added:

 - **Update Alert**
- The following new connector has been added:

 - **SentinelOne - Alert Connector**
- A new predefined widget has been added to the following action:

 - **Update Alert**

**Google Threat Intelligence**: Version 4.0

- The following new action has been added:

 - **Set DTM Alert Analysis**

**Palo Alto Cortex XDR**: Version 18.0

- The following new actions have been added:

 - **Add Comment To Incident**

 - **Execute XQL Search**

 - **Get Incident Details**

**Google Threat Intelligence**: Version 4.0

- Updated the processing of the threat actor entity in the following action:

 - **Enrich Entities**
- Updated the predefined widget in the following actions:

(REGRESSIVE) The widget now works with GTI information. To see the changes, the widget must be re-added to the existing views in playbooks.

 - **Enrich Entities**

 - **Enrich IOCs**
- Added JSON samples to the following action:

 - **Enrich Entities**

**Trend Vision One**: Version 6.0

- Added support for Agent UUID in the following actions:

 - **Enrich Entities**

 - **Execute Custom Script**

 - **Isolate Endpoint**

 - **Unisolate Endpoint**

**Splunk**: Version 58.0

- Updated the alert processing logic in the following connector:

 - **Splunk ES - Notable Events Connector**

**Jira**: Version 48.0

- **Integration**: Updated the SDK version.

Added the ability to modify the `API Root` and `Login API Root` in the following integrations:

- **Azure Active Directory**: Version 18.0

- **Azure AD Identity Protection**: Version 7.0

- **Microsoft Teams**: Version 28.0


**Vertex AI**: Version 4.0

- **Integration**: Increased the default timeout for API requests.

**Microsoft Azure Sentinel**: Version 56.0

- Updated mapping for the `ScheduledAlert` event types in the following connector:

 - **Microsoft Azure Sentinel Incident Connector v2**

**Spanner**

Spanner Graph support of schemaless schemas is [generally available](https://cloud.google.com/products#product-launch-stages) (GA). For more information, see [Manage schemaless data with Spanner Graph](https://cloud.google.com/spanner/docs/graph/manage-schemaless-data).

**Vertex AI Workbench**

**M133 release**

The M133 release of Vertex AI Workbench instances includes the following:

- Patched an incompatibility with the Dataproc JupyterLab plugin ( `dataproc-jupyter-plugin`) and instances with end-user credentials enabled.

**reCAPTCHA**

reCAPTCHA Mobile SDK v18.8.0 is available for Android. This version contains reliability improvements and bug fixes.

## September 16, 2025

**Application Integration**

**Salesforce connected app requires installation for OAuth 2.0 authentication**

A new security requirement from Salesforce restricts the use of uninstalled connected apps. To ensure your Salesforce triggers remain functional, you must install the [connected app](https://help.salesforce.com/s/articleView?id=xcloud.connected_app_create.htm&type=5) in your Salesforce account.

When establishing a new Salesforce trigger using OAuth 2.0 authentication, you are now required to install the connected app within your Salesforce account. This step is also necessary for existing triggers using OAuth 2.0 authentication if the connected app is not already installed, as failure to do so may cause them to stop working.

For more information, see [Install the OAuth 2.0 connected app](https://docs.cloud.google.com/application-integration/docs/configure-salesforce-trigger#post-setup).

**Backup for GKE**

Backup for GKE now supports restoring disks in pre-existing Storage Pools for Hyperdisk Balanced and Hyperdisk Throughput volumes. This feature is available in clusters running the following GKE versions:

- 1.33: Versions `1.33.4-gke.1245000` and later
- 1.34 and later: All versions from `1.34.0-gke.1532000` onwards

**BigQuery**

You can now [access snapshots of Apache Iceberg external tables](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables#query_historical_data) that are retained in your Iceberg metadata by using the `FOR SYSTEM_TIME AS OF` clause. This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

You can use the [`JSON_KEYS` function](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/json_functions#json_keys) to extract unique JSON keys from a JSON expression, and you can specify a [mode](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/json_functions#JSONPath_mode) for some JSON functions that take a JSONPath to allow more flexibility in how the path matches the JSON structure. These features are [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

[SQL code completion](https://docs.cloud.google.com/bigquery/docs/write-sql-gemini) is now available for all BigQuery projects. To learn how to enable and activate Gemini in BigQuery features, see [Set up Gemini in BigQuery](https://docs.cloud.google.com/gemini/docs/bigquery/set-up-gemini). This feature is available in [preview](https://cloud.google.com/products#product-launch-stages).

**Container Optimized OS**

### cos-121-18867-199-65

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.105](https://cos.googlesource.com/third_party/kernel/+/6b5ca3235d0b2ee0728b27431e9c285a91583f4c) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.65/lakitu/gpu_driver_versions.textproto) |

Added GDRCopy kernel module for NVIDIA drivers.

Added support for NVIDIA MFT Tools on arm64.

Updated the Linux kernel to v6.6.105.

Fixed CVE-2025-39782 in the Linux kernel.

Fixed CVE-2025-38608 in the Linux kernel.

Fixed CVE-2025-38622 in the Linux kernel.

Fixed CVE-2025-38639 in the Linux kernel.

Fixed CVE-2025-38572 in the Linux kernel.

Fixed CVE-2025-38588 in the Linux kernel.

Fixed CVE-2025-38349 in the Linux kernel.

Fixed CVE-2025-38550 in the Linux kernel.

Fixed CVE-2025-38568 in the Linux kernel.

Fixed CVE-2025-38645 in the Linux kernel.

Fixed CVE-2025-38640 in the Linux kernel.

Fixed CVE-2025-38528 in the Linux kernel.

Fixed CVE-2025-38563 in the Linux kernel.

Fixed CVE-2025-38539 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811788 -> 811710

### cos-117-18613-339-65

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/125bc228c1f1f826079ca5f36f78bb09932bb486) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.65/lakitu/gpu_driver_versions.textproto) |

Added GDRCopy kernel module for NVIDIA drivers.

Added support for NVIDIA MFT Tools on arm64.

Fixed CVE-2025-38588 in the Linux kernel.

Fixed CVE-2025-38622 in the Linux kernel.

Fixed CVE-2025-38608 in the Linux kernel.

Fixed CVE-2025-38587 in the Linux kernel.

Fixed CVE-2025-38527 in the Linux kernel.

Fixed CVE-2025-38571 in the Linux kernel.

Fixed CVE-2025-38572 in the Linux kernel.

Fixed CVE-2025-38566 in the Linux kernel.

Fixed CVE-2025-38568 in the Linux kernel.

Fixed CVE-2025-38565 in the Linux kernel.

Fixed CVE-2025-38639 in the Linux kernel.

Fixed CVE-2025-38645 in the Linux kernel.

Fixed CVE-2025-38640 in the Linux kernel.

Fixed CVE-2025-38528 in the Linux kernel.

Fixed CVE-2025-38539 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811749 -> 811774

### cos-beta-125-19216-0-47

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.41](https://cos.googlesource.com/third_party/kernel/+/fcd7852f14840b42feeae954c5e2b8d5b3da6958) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.47/lakitu/gpu_driver_versions.textproto) |

Fixed a kernel bug which caused boot to fail for n4 machine types.

Added GDRCopy kernel module for NVIDIA drivers.

Added support for NVIDIA MFT Tools on arm64.

Fixed CVE-2025-38640 in the Linux kernel.

Fixed CVE-2025-38614 in the Linux kernel.

Fixed CVE-2025-38587 in the Linux kernel.

Fixed CVE-2025-38588 in the Linux kernel.

Fixed CVE-2025-38572 in the Linux kernel.

Fixed CVE-2025-38622 in the Linux kernel.

Fixed CVE-2025-38608 in the Linux kernel.

Fixed CVE-2025-38565 in the Linux kernel.

Fixed CVE-2025-38645 in the Linux kernel.

Fixed CVE-2025-38571 in the Linux kernel.

Fixed CVE-2025-38568 in the Linux kernel.

Fixed CVE-2025-38639 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811507 -> 811500

### cos-113-18244-448-43

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.144](https://cos.googlesource.com/third_party/kernel/+/e585ffc1d4d502fa00b73b252e2d9076f070513d) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.43/lakitu/gpu_driver_versions.textproto) |

Added GDRCopy kernel module for NVIDIA drivers.

Added IPv6 support for machines using the IDPF driver.

Fixed CVE-2025-38608 in the Linux kernel.

Fixed CVE-2025-38639 in the Linux kernel.

Fixed CVE-2025-38572 in the Linux kernel.

Fixed CVE-2025-38553 in the Linux kernel.

Fixed CVE-2025-38550 in the Linux kernel.

Fixed CVE-2025-38588 in the Linux kernel.

Fixed CVE-2025-38587 in the Linux kernel.

Fixed CVE-2025-38527 in the Linux kernel.

Fixed CVE-2025-38622 in the Linux kernel.

Fixed CVE-2025-38528 in the Linux kernel.

Fixed CVE-2025-38563 in the Linux kernel.

Fixed CVE-2025-38565 in the Linux kernel.

Fixed CVE-2025-38539 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812017 -> 811983

### cos-109-17800-570-46

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.143](https://cos.googlesource.com/third_party/kernel/+/21a09914420b38facc9d5d41d6790e66c9786c31) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/17800.570.46/lakitu/gpu_driver_versions.textproto) |

Added GDRCopy kernel module for NVIDIA drivers.

Fixed CVE-2025-38608 in the Linux kernel.

Fixed CVE-2025-38639 in the Linux kernel.

Fixed CVE-2025-38622 in the Linux kernel.

Fixed CVE-2025-38572 in the Linux kernel.

Fixed CVE-2025-38588 in the Linux kernel.

Fixed CVE-2025-38565 in the Linux kernel.

Fixed CVE-2025-38587 in the Linux kernel.

Fixed CVE-2025-38539 in the Linux kernel.

Fixed CVE-2025-38645 in the Linux kernel.

Fixed CVE-2025-38528 in the Linux kernel.

Fixed CVE-2025-38527 in the Linux kernel.

Fixed CVE-2025-38553 in the Linux kernel.

Fixed CVE-2025-38550 in the Linux kernel.

Fixed CVE-2025-38563 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812270 -> 812272

### cos-dev-129-19279-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.46](https://cos.googlesource.com/third_party/kernel/+/345ad6a408b0f8b808d2818aafac95e470de47c1) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19279.0.0/lakitu/gpu_driver_versions.textproto) |

Fixed a kernel bug which caused boot to fail for n4 machine types.

Updated the Linux kernel to v6.12.46.

Added GDRCopy kernel module for NVIDIA drivers.

Added support for NVIDIA MFT Tools on arm64.

Runtime sysctl changes:

- Changed: fs.file-max: 811510 -> 811423

**Google Cloud Architecture Center**

(New guide) [Multi-agent AI system in Google Cloud](https://cloud.google.com/architecture/multiagent-ai-system): A reference architecture to help you design robust multi-agent AI systems in Google Cloud.

**Google Cloud Armor**

Cloud Armor support for [organization-scoped address groups](https://docs.cloud.google.com/armor/docs/address-groups-overview#organization-scoped-address-group) for security policies is Generally Available.

**Google SecOps**

**Migrate SOAR to Google Cloud**

We're actively migrating all SOAR customers and partners to their respective Google Cloud projects. This migration unifies your SOAR experience with your existing cloud environment. For more information, see [SOAR migration overview](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-to-gcp) and [FAQ](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-soar-faq).

**Google SecOps SIEM**

**Migrate SOAR to Google Cloud**

We're actively migrating all SOAR customers and partners to their respective Google Cloud projects. This migration unifies your SOAR experience with your existing cloud environment. For more information, see [SOAR migration overview](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-to-gcp) and [FAQ](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-soar-faq).

**Migrate SOAR to Google Cloud**

All customers and partners are being migrated from SOAR to Google Cloud. For more information, see [SOAR migration overview](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-to-gcp) and [FAQ](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-soar-faq).

Release 6.3.61 is being rolled out to the first phase of regions as listed [here](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains internal and customer bug fixes.

**Google SecOps SOAR**

**Migrate SOAR to Google Cloud**

All customers and partners are being migrated from SOAR to Google Cloud. For more information, see [SOAR migration overview](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-to-gcp) and [FAQ](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/migrate-soar-faq).

Release 6.3.61 is being rolled out to the first phase of regions as listed [here](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains internal and customer bug fixes.

**Model Armor**

Model Armor is integrated with Google Agentspace to provide greater insights and enhanced security of your agent interactions by default. For more information, see [Integration with Google Agentspace](https://cloud.google.com/security-command-center/docs/model-armor-agentspace-integration).

**Oracle Database@Google Cloud**

Oracle Database@Google Cloud introduces zones in existing supported regions. You can select a zone for Exadata Infrastructure instances, VM clusters, ODB Networks, and DB systems while provisioning these resources. This feature is [generally available (GA)](https://cloud.google.com/products#product-launch-stages). See [Supported regions and zones](https://docs.cloud.google.com/oracle/database/docs/regions-and-zones).

**Security Command Center**

Model Armor is integrated with Google Agentspace to provide greater
insights and enhanced security of your agent interactions by default. For more
information, see
[Integration with Google Agentspace](https://docs.cloud.google.com/security-command-center/docs/model-armor-agentspace-integration).

## September 15, 2025

**BigQuery**

In the BigQuery Studio, in the Explorer pane, you can now [open saved queries in Connected Sheets](https://docs.cloud.google.com/bigquery/docs/manage-saved-queries#open-saved-queries-in-sheets). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

You can now enable the [BigQuery advanced runtime](https://docs.cloud.google.com/bigquery/docs/advanced-runtime) to improve query execution time and slot usage. This feature is [generally available](https://cloud.google.com/products/#product-launch-stages) (GA).
Between September 15, 2025 and early 2026, the BigQuery advanced runtime will become the default runtime for all projects.

### Java

#### [2.55.0](https://github.com/googleapis/java-bigquery/compare/v2.54.2...v2.55.0) (2025-09-12)

##### Features

- **bigquery:** Add custom ExceptionHandler to BigQueryOptions ( [#3937](https://github.com/googleapis/java-bigquery/issues/3937)) ( [de0914d](https://github.com/googleapis/java-bigquery/commit/de0914ddbccf988294d50faf56a515e58ab3505d))

##### Dependencies

- Update dependency com.google.cloud:google-cloud-bigquerystorage-bom to v3.17.0 ( [#3954](https://github.com/googleapis/java-bigquery/issues/3954)) ( [e73deed](https://github.com/googleapis/java-bigquery/commit/e73deed9c68a45023d02b40144c304329d6b5829))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#3952](https://github.com/googleapis/java-bigquery/issues/3952)) ( [79b7557](https://github.com/googleapis/java-bigquery/commit/79b7557501d318fd92b90a681036fe6a1aa1bac4))

### Python

#### [3.37.0](https://github.com/googleapis/python-bigquery/compare/v3.36.0...v3.37.0) (2025-09-08)

##### Features

- Updates to fastpath query execution ( [#2268](https://github.com/googleapis/python-bigquery/issues/2268)) ( [ef2740a](https://github.com/googleapis/python-bigquery/commit/ef2740a158199633b5543a7b6eb19587580792cd))

##### Bug Fixes

- Remove deepcopy while setting properties for \_QueryResults ( [#2280](https://github.com/googleapis/python-bigquery/issues/2280)) ( [33ea296](https://github.com/googleapis/python-bigquery/commit/33ea29616c06a2e2a106a785d216e784737ae386))

##### Documentation

- Clarify that the presence of `XyzJob.errors` doesn't necessarily mean that the job has not completed or was unsuccessful ( [#2278](https://github.com/googleapis/python-bigquery/issues/2278)) ( [6e88d7d](https://github.com/googleapis/python-bigquery/commit/6e88d7dbe42ebfc35986da665d656b49ac481db4))
- Clarify the api\_method arg for client.query() ( [#2277](https://github.com/googleapis/python-bigquery/issues/2277)) ( [8a13c12](https://github.com/googleapis/python-bigquery/commit/8a13c12905ffcb3dbb6086a61df37556f0c2cd31))

**Bigtable**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Node.js

### Changes for [@google-cloud/bigtable](https://github.com/googleapis/nodejs-bigtable)

#### [6.4.1](https://github.com/googleapis/nodejs-bigtable/compare/v6.4.0...v6.4.1) (2025-09-09)

##### Bug Fixes

- Directly import JS-native impl for crc32c on non-x64 platforms to avoid segfault ( [#1715](https://github.com/googleapis/nodejs-bigtable/issues/1715)) ( [9848963](https://github.com/googleapis/nodejs-bigtable/commit/98489637befe779df0438f466eecb0428222a29a))

### Java

### Changes for [google-cloud-bigtable](https://github.com/googleapis/java-bigtable)

#### [2.66.0](https://github.com/googleapis/java-bigtable/compare/v2.65.1...v2.66.0) (2025-09-10)

##### Features

- Add support for Proto and Enum types ( [#2662](https://github.com/googleapis/java-bigtable/issues/2662)) ( [da3065d](https://github.com/googleapis/java-bigtable/commit/da3065db331be191fdf9e06be71e45c7832574ea))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#2668](https://github.com/googleapis/java-bigtable/issues/2668)) ( [06ac93e](https://github.com/googleapis/java-bigtable/commit/06ac93e810830f9c04920b488d9a10af8995a6f3))

**Cloud Asset Inventory**

The following resource types are publicly available through the [ExportAssets](https://docs.cloud.google.com/asset-inventory/docs/reference/rest/v1/TopLevel/exportAssets), [ListAssets](https://docs.cloud.google.com/asset-inventory/docs/listing-assets), [BatchGetAssetsHistory](https://docs.cloud.google.com/asset-inventory/docs/reference/rest/v1/TopLevel/batchGetAssetsHistory), [QueryAssets](https://docs.cloud.google.com/asset-inventory/docs/reference/rest/v1/TopLevel/queryAssets), [Feed](https://docs.cloud.google.com/asset-inventory/docs/reference/rest/v1/feeds), and Search ( [SearchAllResources](https://docs.cloud.google.com/asset-inventory/docs/reference/rest/v1/TopLevel/searchAllResources), [SearchAllIamPolicies](https://docs.cloud.google.com/asset-inventory/docs/reference/rest/v1/TopLevel/searchAllIamPolicies)) APIs.

- Identity and Access Management

 - `iam.googleapis.com/OauthClient`
 - `iam.googleapis.com/OauthClientCredential`
 - `iam.googleapis.com/WorkforcePool`
 - `iam.googleapis.com/WorkforcePoolProvider`
 - `iam.googleapis.com/WorkforcePoolProviderKey`
 - `iam.googleapis.com/WorkloadIdentityPool`
 - `iam.googleapis.com/WorkloadIdentityPoolProvider`
 - `iam.googleapis.com/WorkloadIdentityPoolProviderKey`

**Cloud Database Migration Service**

Gemini-powered conversion features for heterogeneous migrations
in Database Migration Service are now generally available
( [GA](https://cloud.google.com/products#product-launch-stages)).

For more information, see
[Accelerate code and schema conversion with Gemini](https://cloud.google.com/database-migration/docs/convert-sql-with-dms#gemini-conversion).

**Cloud Logging**

### Java

#### [3.23.4](https://github.com/googleapis/java-logging/compare/v3.23.3...v3.23.4) (2025-09-11)

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.1 ( [1438bff](https://github.com/googleapis/java-logging/commit/1438bff5bc7028fbf125895f0bdd2bb50490effa))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#1853](https://github.com/googleapis/java-logging/issues/1853)) ( [c21a635](https://github.com/googleapis/java-logging/commit/c21a635f054b1cd8a6e5aea7450017af85ba03c7))
- Update googleapis/sdk-platform-java action to v2.62.1 ( [#1855](https://github.com/googleapis/java-logging/issues/1855)) ( [b6ce498](https://github.com/googleapis/java-logging/commit/b6ce4988391dba73e019aa9f597ce6cc23f81a8c))

**Cloud Monitoring**

When viewing a chart, you can now open a flyout that displays the chart and
related log entries. To explore your metric and log data in more detail,
you can then use the toolbars and menus in the flyout. To learn more,
see the following:

- [Correlate metric and log data](https://docs.cloud.google.com/monitoring/charts/working-with-charts#correlate-telemetry)
- [Explore application telemetry](https://docs.cloud.google.com/monitoring/docs/application-monitoring#explore-application)

**Cloud Storage**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Node.js

### Changes for [@google-cloud/storage](https://github.com/googleapis/nodejs-storage)

#### [7.17.1](https://github.com/googleapis/nodejs-storage/compare/v7.17.0...v7.17.1) (2025-08-27)

##### Bug Fixes

- Respect useAuthWithCustomEndpoint flag for resumable uploads ( [#2637](https://github.com/googleapis/nodejs-storage/issues/2637)) ( [707b4f2](https://github.com/googleapis/nodejs-storage/commit/707b4f2fe1d67878bcd8f1434e4cbb57c951994e))

### Java

### Changes for [google-cloud-storage](https://github.com/googleapis/java-storage)

#### [2.57.0](https://github.com/googleapis/java-storage/compare/v2.56.0...v2.57.0) (2025-09-09)

##### Features

- Add BlobInfo.ObjectContexts ( [#3259](https://github.com/googleapis/java-storage/issues/3259)) ( [485aefd](https://github.com/googleapis/java-storage/commit/485aefd3047c52c98d8bd913033c8aee1473e988))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.1 ( [0e348db](https://github.com/googleapis/java-storage/commit/0e348dbee247e1e65713d0155e1aa29ae5c5e0e4))
- Update BlobAppendableUpload implementation to periodically flush for large writes ( [#3278](https://github.com/googleapis/java-storage/issues/3278)) ( [d0ffe18](https://github.com/googleapis/java-storage/commit/d0ffe18084b32936c889bb280005294c7ae7064d))
- Update otel integration to properly activate span context for lazy RPCs such as reads & writes pt.2 ( [#3277](https://github.com/googleapis/java-storage/issues/3277)) ( [3240f67](https://github.com/googleapis/java-storage/commit/3240f67c192a855c92256526aeb2fa689ea15445))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#3280](https://github.com/googleapis/java-storage/issues/3280)) ( [d046ea3](https://github.com/googleapis/java-storage/commit/d046ea3da19288b64c48300bdd4f94a0ebf35458))
- Update googleapis/sdk-platform-java action to v2.62.1 ( [#3281](https://github.com/googleapis/java-storage/issues/3281)) ( [c9078bb](https://github.com/googleapis/java-storage/commit/c9078bb98e3999234f95ab2e4c842c9dd7191c3d))

**Cluster Toolkit**

Cluster Toolkit release version v1.66.0 is available. This release
enables Cloud Storage FUSE for H4D machine types and sets the
default cluster availability to zonal, as well as other minor changes. For more
information about this release, see the [Release Announcement on\
GitHub](https://github.com/GoogleCloudPlatform/cluster-toolkit/discussions/4655).

**Compute Engine**

**Generally available**: You can decrease a Compute Engine instance shutdown time by skipping the guest OS shutdown. This action speeds up an instance stop or deletion operation to release resources and quota faster. However, as abrupt guest OS shutdowns may cause data loss or corrupt file system data, we recommend that you skip a guest OS shutdown only when you delete instances, or when you stop instances which boot disks you don't plan to reuse. For more information, see [Decrease Compute Engine instances shutdown time](https://docs.cloud.google.com/compute/docs/instances/decrease-shutdown-time).

**Dataproc**

New [Dataproc on Compute Engine subminor image versions](https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-version-clusters):

- 2.0.149-debian10, 2.0.149-ubuntu18, 2.0.149-rocky8
- 2.1.98-debian11, 2.1.98-ubuntu20, 2.1.98-ubuntu20-arm, 2.1.98-rocky8
- 2.2.66-debian12, 2.2.66-ubuntu22, 2.2.66-ubuntu22-arm, 2.2.66-rocky9
- 2.3.13-debian12, 2.3.13-ubuntu22, 2.3.13-ubuntu22-arm, 2.3.13-ml-ubuntu22, 2.3.13-rocky9

**Firestore in Datastore mode**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-datastore](https://github.com/googleapis/java-datastore)

#### [2.32.0](https://github.com/googleapis/java-datastore/compare/v2.31.4...v2.32.0) (2025-09-12)

##### Features

- Add sample code for connection pooling ( [#1947](https://github.com/googleapis/java-datastore/issues/1947)) ( [57981db](https://github.com/googleapis/java-datastore/commit/57981db8fb73f35bf72a9c1c5d53bd06dedf0ebc))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#1963](https://github.com/googleapis/java-datastore/issues/1963)) ( [833a34a](https://github.com/googleapis/java-datastore/commit/833a34a7e5ab1194d2ac8ebf097d7c300d7e8d37))

**Gemini Enterprise**

**Google Agentspace and Google NotebookLM Enterprise: Model Armor**

Model Armor helps proactively screen prompts and responses within Agentspace apps and NotebookLM Enterprise instances. For more information on how administrators can enable this feature, see:

- [Enable Model Armor in Google Agentspace](https://cloud.google.com/agentspace/docs/enable-model-armor)
- [Enable Model Armor in NotebookLM Enterprise](https://cloud.google.com/agentspace/notebooklm-enterprise/docs/enable-model-armor)

**Google Agentspace: Real-time sync (Public preview)**

Real-time sync uses webhooks to receive notifications when data is created, updated, and deleted in a third-party data source. Notifications typically arrive within minutes of the event. The following data stores support real-time sync:

- [Jira Cloud](https://cloud.google.com/agentspace/agentspace-enterprise/docs/connect-jira-cloud#enable_real-time_sync)
- [Confluence Cloud](https://cloud.google.com/agentspace/agentspace-enterprise/docs/connect-confluence-cloud#enable_real-time_sync)
- [Microsoft OneDrive](https://cloud.google.com/agentspace/agentspace-enterprise/docs/connect-onedrive#real-time-sync)
- [Microsoft SharePoint Online](https://cloud.google.com/agentspace/agentspace-enterprise/docs/connect-sharepoint-online#real-time-sync)
- [ServiceNow](https://cloud.google.com/agentspace/agentspace-enterprise/docs/connect-servicenow#real-time-sync)

Support for real-time sync for these data stores is in Public preview.

**Generative AI on Vertex AI**

**Imagen**

We improved Imagen's virtual try-on model, `virtual-try-on-preview-08-04`, so that it is better at preserving the person's body shape and preserving the garment product's identity.

**Google Cloud VMware Engine**

VMware Engine `ve2` nodes are now available in the following additional region and zone:

- The Milan, Italy, Europe region ( `europe-west8-a`).
- The Melbourne, Australia ( `australia-southeast2-b`) zone in the Melbourne, Australia region ( `australia-southeast2`).

**Google Distributed Cloud (software only) for VMware**

Google Distributed Cloud (software only) for VMware 1.31.900-gke.38 is now available for [download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/downloads). To upgrade, see [Upgrade a cluster](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/upgrading). Distributed Cloud 1.31.900-gke.38 runs on Kubernetes v1.31.12-gke.200.

If you are using a third-party storage vendor, check the [GDC Ready storage partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document to make sure the storage vendor has already passed the qualification for this release.

After a release, it takes approximately 7 to 14 days for the version to become available for use with [GKE On-Prem API clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/cluster-lifecycle-management-tools): the Google Cloud console, the gcloud CLI, and Terraform.

The following issues were fixed in 1.31.900-gke.38:

- Fixed vulnerabilities listed in [Vulnerability fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/vulnerabilities).

**Google Distributed Cloud (software only) for bare metal**

Google Distributed Cloud for bare metal 1.31.900-gke.38 is now available for
[download](https://cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/downloads).
To upgrade, see [Upgrade\
clusters](https://cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade).
Google Distributed Cloud for bare metal 1.31.900-gke.38 runs on Kubernetes
v1.31.10-gke.300.

After a release, it takes approximately 7 to 14 days for the version to become
available for installations or upgrades with the [GKE On-Prem API\
clients](https://cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/installing/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

If you use a third-party storage vendor, check the [Ready storage\
partners](https://cloud.google.com/anthos/docs/resources/partner-storage)
document to make sure the storage vendor has already passed the qualification
for this release of Google Distributed Cloud for bare metal.

The following issues were fixed in 1.31.900-gke.38:

- Fixed vulnerabilities listed in [Vulnerability\
fixes](https://cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities).

For information about the latest known issues, see [Google Distributed Cloud for\
bare metal known\
issues](https://cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/troubleshooting/known-issues)
in the Troubleshooting section.

**Google Distributed Cloud connected**

This is a minor release of Google Distributed Cloud connected (version 1.11.0). Google Distributed Cloud software updates
roll out gradually across regions. The latest version might not be immediately available on your Google Distributed Cloud
connected deployment.

The following new functionality has been introduced in this release of Google Distributed Cloud connected:

- **Backup for VM workloads on GDC connected servers.** You can now backup and restore virtual machine workloads on your Google Distributed Cloud connected servers deployment, including scheduling. For more information, see [Back up a virtual machine](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/vm-servers#back_up_a_virtual_machine).

- **Configurable runtime class for container workloads.** As part of gVisor integration in Google Distributed Cloud connected, you can now specify the default runtime class for container workloads at both Pod and cluster level. Cluster-level runtime class selection is a preview-level feature. For more information, see [Configure the runtime class for a Pod](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/deploy#runtime-class).

- **Island mode networking.** Google Distributed Cloud connected now supports [island mode networking](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/reference/flat-vs-island-network) on secondary network interfaces. For more information, see [(Optional) Configure island mode](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/networking#island-mode).

- **`AppArmor` sandboxing audit logs for VM workloads.** Google Distributed Cloud connected now lets you enable audit logs for virtual machine workloads sandboxed using `AppArmor` policies. To enable audit log emission on an existing virtual machine workload, restart the corresponding virtual machine. For more information, see [View AppArmor sandboxing audit logs](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/vm-servers#view_apparmor_sandboxing_audit_logs).

- **CoreDNS resolution for secondary networks.** Google Distributed Cloud connected now supports specifying a CIDR block for use with secondary networks at both Pod and cluster level. This allows for CoreDNS resolution on secondary network interfaces. For more information, see [`Network` resource](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/network-function#Network).

- **Access clusters through Connect Gateway.** You can now access your Google Distributed Cloud connected clusters through Connect Gateway. For more information, see [Obtain cluster credentials through Connect Gateway](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/clusters#gateway).

- **VNC support for accessing VM workloads through Connect Gateway.** You can now use VNC to access your virtual machine workloads through Connect Gateway.


Security mitigations for the following vulnerabilities have been implemented in this release of Google Distributed Cloud connected:

- **OS layer security mitigations:** CVE-2025-31498, CVE-2024-48615, CVE-2016-1585.

- **GDC software-only security mitigations:** All mitigations listed in the [GDC software-only release notes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities) up to version [1.32.100](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities#1.32) (inclusive).


The following Google Distributed Cloud connected components have been updated:

- **GDC software-only has been updated** to version 1.32.100. (This component was formerly known as GKE on Bare Metal and as Anthos Clusters on Bare Metal.)

- **Kubernetes** has been updated to version 1.32.4-gke.200.


The following issues have been resolved in this release of Google Distributed Cloud connected:

- **Machines no longer experience intermittent connectivity loss.** Google Distributed Cloud connected machines no longer experience intermittent connectivity loss; the underlying rare condition that can occur with fleet credential management has been resolved.

- **VNC sessions through Connect Gateway are now more resilient.** The stability of VNC sessions to virtual machine workloads through Connect Gateway has been improved.


This release of Google Distributed Cloud connected contains the following known issues:

- **The `gvisor` runtime class is incompatible with Symcloud Storage persistent volumes in block mode.** If you set a workload that uses Symcloud Storage persistent volumes in block mode to use the `gvisor` runtime class, the workload fails. Symcloud Storage persistent volumes in filesystem mode are not affected.

- **Cilium does not differentiate between TCP and UDP protocols.** Cilium does not differentiate between TCP and UDP protocols for services that use both protocols on the same port number and routes traffic for both protocols to the same backend pods. This can render such services non-functional. To work around this issue, use a different port for each protocol.

- **Overlapping the Pod and cluster CIDR blocks for secondary networks causes network failure.** If you specify overlapping CIDR blocks for Pods and clusters using the `annotations.networking.gke.io/gdce-pod-cidr` and `annotations.networking.gke.io/gke-gateway-clusterip-cidr` annotations in the `Network` resource, the Google Distributed Cloud connected virtual networking subsystem might behave erratically, including loss of connectivity. Follow the guidelines in [(Optional) Configure island mode](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/networking#island-mode) to prevent this issue.

- **The `anthos-multinet` container might take up to two hours to fully start.** You might intermittently experience a slower than normal startup for the `anthos-multinet` container (up to two hours). To remedy this issue, contact [Google Support](https://docs.cloud.google.com/distributed-cloud/edge/latest/docs/getting-support).


**Google SecOps SIEM**

[Release 6.3.60](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#September_07_2025) is now available for all regions.

**Google SecOps SOAR**

[Release 6.3.60](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#September_07_2025) is now available for all regions.

**Model Armor**

[Model Armor integration with Google Kubernetes Engine](https://cloud.google.com/security-command-center/docs/model-armor-gke-integration) is available in [General Availability](https://cloud.google.com/products#product-launch-stages).

**Oracle Database@Google Cloud**

Oracle Database@Google Cloud supports Oracle Base Database Service, which lets you [create DB systems through Google Cloud Console and Google Cloud API](https://docs.cloud.google.com/oracle/database/docs/create-base-db-system). This feature is [generally available (GA)](https://cloud.google.com/products#product-launch-stages).

**Pub/Sub**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-pubsub](https://github.com/googleapis/java-pubsub)

#### [1.141.4](https://github.com/googleapis/java-pubsub/compare/v1.141.3...v1.141.4) (2025-09-11)

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.1 ( [ac08d5f](https://github.com/googleapis/java-pubsub/commit/ac08d5f6ead8071ab0e068e32fd5ae0ae2731c34))

##### Dependencies

- Update actions/checkout action to v5 ( [#2531](https://github.com/googleapis/java-pubsub/issues/2531)) ( [f687f11](https://github.com/googleapis/java-pubsub/commit/f687f117fc435ee8b1f15b8802ecc989f1e2747e))
- Update actions/setup-java action to v5 ( [#2535](https://github.com/googleapis/java-pubsub/issues/2535)) ( [2ed87d2](https://github.com/googleapis/java-pubsub/commit/2ed87d2b7e28af99cfda00b4b69fb5cb2f448584))
- Update dependency com.google.cloud:google-cloud-bigquery to v2.54.2 ( [#2538](https://github.com/googleapis/java-pubsub/issues/2538)) ( [10a8283](https://github.com/googleapis/java-pubsub/commit/10a8283292e58b0c73b9c57ff36ddd71b8b83467))
- Update dependency com.google.cloud:google-cloud-storage to v2.56.0 ( [#2536](https://github.com/googleapis/java-pubsub/issues/2536)) ( [80d9ca1](https://github.com/googleapis/java-pubsub/commit/80d9ca10d3a2656852422858f032bb6629102cfb))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.1 ( [#2544](https://github.com/googleapis/java-pubsub/issues/2544)) ( [9fe7550](https://github.com/googleapis/java-pubsub/commit/9fe75506eedf42f31b95ddf2699cf332334caf0d))
- Update googleapis/sdk-platform-java action to v2.62.1 ( [#2545](https://github.com/googleapis/java-pubsub/issues/2545)) ( [17f28ef](https://github.com/googleapis/java-pubsub/commit/17f28ef853a21303346a305e4d8e9b63a916edc7))

**Retail API**

**Vertex AI Search for commerce: Additional languages added to search (GA)**

Additional languages, including Urdu and Serbian (Cyrillic), are supported in Vertex AI Search for commerce.

For a list of the languages supported, see [Supported world languages](https://cloud.google.com/retail/docs/supported-languages#search-languages).

**Security Command Center**

[Model Armor integration with Google Kubernetes Engine](https://docs.cloud.google.com/security-command-center/docs/model-armor-gke-integration)
is available in
[General Availability](https://cloud.google.com/products#product-launch-stages).

The **Findings** page in Security Command Center has been improved.

- With Security Command Center Premium and Enterprise, the page includes the following
predefined filter views that return a specific category of findings.

 - Premium service tier: **All Findings**, **Vulnerabilities**, **Identity**,
 and **Threats**.
 - Enterprise service tier: **All Findings**, **Vulnerabilities**,
 **Identity**, **Data**, and **Code**.
- With Security Command Center Enterprise, the page includes a selector to filter by cloud
provider: Google Cloud, Amazon Web Service (AWS), and Microsoft Azure.


For more information, see
[Review and manage findings](https://docs.cloud.google.com/security-command-center/docs/review-manage-findings#use_predefined_filter_views).

**Service Extensions**

To protect AI workloads, you can [configure traffic extensions to call the Model Armor service](https://docs.cloud.google.com/service-extensions/docs/configure-extensions-to-google-services#configure-traffic-ma) on supported Application Load Balancers. This feature is in **General Availability**.

**Text-to-Speech**

Chirp 3: HD voices is available on the `asia-northeast1` endpoint. For more information, see [Chirp 3: HD voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd).

**Vertex AI**

**Vector Search indexes optimized for storage (Preview)**

Storage-optimized Vector Search offers a cost-effective solution for searching massive datasets. This new tier is ideal for large-scale RAG and semantic search applications, and simplifies development with a new auto-tuning feature that eliminates the need to manage the underlying index configuration. This feature is available in Preview.

For more information, see [Storage-optimized Vector Search](https://docs.cloud.google.com/vertex-ai/docs/vector-search/storage-optimized-vector-search).

**reCAPTCHA**

reCAPTCHA Mobile SDK 18.8.0 is available for iOS. This version contains the following changes:

- Reliability improvements and bug fixes
- Swift 6 and Xcode 26.0 support
- The minimum supported version is iOS 15. This is in accordance with the [compatibility guidelines for Xcode 16](https://developer.apple.com/support/xcode/).

## September 14, 2025

**Apigee UI**

On September 14, 2025, we released an updated version of the Apigee UI.

**Added icon to proxy and sharedflow editor to mark unused policies**

If a policy has yet to be [attached to any flow](https://docs.cloud.google.com/apigee/docs/api-platform/develop/attaching-and-configuring-policies-management-ui#attaching-a-policy-to-a-flow) in the configuration, an icon now displays next to that policy in the Proxy Editor side navigation to signify that the policy is currently unused in the proxy or sharedflow.

## September 12, 2025

**Apigee APIM Operator**

On September 12, 2025, we released an updated version of Apigee (1-16-0-apigee-2).

| Bug ID | Description |
| --- | --- |
| **N/A** | **Security fix for `apigee-runtime`.** |

**Apigee X**

On September 12, 2025, we released an updated version of Apigee (1-16-0-apigee-2).

| Bug ID | Description |
| --- | --- |
| **N/A** | **Security fix for `apigee-runtime`.** |

**Carbon Footprint**

We have corrected an issue affecting the market-based Scope 2 emissions for the europe-west2 (London) region in the July 2025 Carbon Footprint data.

In the [July 2025 methodology update](https://cloud.google.com/carbon-footprint/docs/release-notes#August_14_2025), renewable energy coverage was misapplied to the Scope 2 market-based emissions in the europe-west2 (London) region. This resulted in non-zero Scope 2 market-based emissions for europe-west2. This inconsistency arose from evolving RE100 market-boundary guidance following Brexit. While RE100 guidance excludes the UK from the EU market-boundary post-Brexit, it allows for the use of previously purchased EU energy attribute certificates (EACs) with sufficiently close vintages to be applied against UK consumption in 2024. Google's application of these EACs to UK consumption results in zero Scope 2 market-based emissions in the europe-west2 (London).

We have corrected our data to align with the RE100 market boundaries guidance and our corporate environmental reporting of matched renewable energy. Scope 2 market-based emissions for europe-west2 are now correctly reported as zero for July 2025, using 2024 renewable energy coverage consistent with Google's environmental report.

- To correct your historical data, please [run a backfill](https://cloud.google.com/bigquery/docs/working-with-transfers#manually_trigger_a_transfer_or_backfill) for July 2025 in your carbon footprint export. Due to a half-month lag in our data release, you will need to backfill the data for August 15, 2025, which will then update the July 2025 data in your BigQuery table.

Data for August 2025, available on September 15, 2025, will automatically reflect this correction. Data for all previous periods remains unaffected.

**Cloud Healthcare API**

- `Accept-Encoding` compression headers on DICOM frame requests that contain
uncompressed pixel data (as defined by the DICOM transfer syntax) are now
supported and can return compressed results

**Note**: For very large downlinks and very large files where downlink vastly
outpaces compression speed, latency may slightly increase. Compression can be
disabled by not including the header in these cases.

**Cloud Load Balancing**

The global and classic external Application Load Balancers implemented on Google Front-Ends (GFEs) now support HTTP/1.0 explicitly as a protocol during ALPN (Application-Layer Protocol Negotiation) negotiation.

Previously, when the GFEs didn't support HTTP/1.0 explicitly, the GFE would return an `SSL_TLSEXT_ERR_NOACK` response, disable ALPN, and fall back to using HTTP/1 (which includes HTTP/1.0 and HTTP/1.1) as the default application protocol. After this change, GFEs will instead return `HTTP/1.0`, which provides clients with positive confirmation that their advertised `HTTP/1.0` was accepted.

You are not expected to make any changes with this update. If a TLS handshake with HTTP/1.0 is unsuccessful, please contact [support](https://cloud.google.com/load-balancing/docs/getting-support).

**Cloud SQL for PostgreSQL**

If a specific active query is blocked or running much longer than expected, it can block other dependent queries. Cloud SQL for PostgreSQL offers an optional feature that lets you terminate specific long-running or blocked active queries.

For more information, see [Blocked active queries (Preview)](https://cloud.google.com/sql/docs/postgres/monitor-active-queries#blocked-active-queries).

**Compute Engine**

**Preview**: H4D VMs, designed for high performance computing (HPC) workloads, are now in preview. Based on 5th generation AMD EPYC Turin with Cloud RDMA 200 Gbps networking, H4D VMs offer 192 cores (SMT disabled), up to 1,488 GB of memory, and 3,750 GiB of Local SSD. H4D is optimized for tightly-coupled applications that scale across multiple nodes and offers RDMA-enabled 200 Gbps networking.

For more information, see [H4D machine series](https://docs.cloud.google.com/compute/docs/compute-optimized-machines#h4d_series).

**Identity and Access Management**

IAM offers predefined roles that are tailored to specific job functions. These roles cover all of the permissions that a user might need to perform their job. This feature is [generally available](https://cloud.google.com/products#product-launch-stages).

For more information, see [Predefined roles for job functions](https://docs.cloud.google.com/iam/docs/job-functions/roles-for-job-functions).

Permission errors in the Google Cloud console contain actionable steps for remediation. For more information, see [Troubleshoot permission error messages](https://docs.cloud.google.com/iam/docs/permission-error-messages).

**Security Command Center**

Security Command Center has improved the automatic selection of resources when running
attack path simulations using the default high-value resource set.

[Risk Engine](https://docs.cloud.google.com/security-command-center/docs/attack-exposure-supported-features) uses
heuristics to identify resources used for non-production purposes. To help
ensure that you have information about the most important assets, Risk Engine
calculates the attack exposure score for all other resources in the default
high-value resource set before calculating the attack exposure score for these
non-production resources.

To customize the high-value resource set, see
[Define and manage your high-value resource set](https://docs.cloud.google.com/security-command-center/docs/attack-exposure-define-high-value-resource-set).
For information about Risk Engine, see
[Attack exposure scores and attack paths](https://docs.cloud.google.com/security-command-center/docs/attack-exposure-learn).

Security Command Center changed how Google Cloud subnets are handled when running
[attack path simulations](https://docs.cloud.google.com/security-command-center/docs/attack-exposure-learn). The result
is that attack paths are more accurate in relation to networking. Certain
customers with specific Google Cloud subnet configurations, for example, when a
VPC connector accesses a subnetwork, may see significant changes to toxic
combinations, chokepoints, and attack exposure scores.

**Virtual Private Cloud**

You can create a VPC network that supports RDMA over [Falcon transport](https://cloud.google.com/blog/topics/systems/introducing-falcon-a-reliable-low-latency-hardware-transport), which lets you run AI and high performance computing (HPC) workloads on VM instances that have the `IRDMA` network interface type in Google Cloud, such as H4D instances. This feature is available in **Preview**. For more information, see [RDMA network profiles](https://cloud.google.com/vpc/docs/rdma-network-profiles).

## September 11, 2025

**AlloyDB for PostgreSQL**

AlloyDB supports
[C4A Arm VMs](https://docs.cloud.google.com/compute/docs/general-purpose-machines#c4a_series)
on Google's custom-built Axion processors. C4A VMs are available as predefined
configurations from 1, 4, 8, 16, 32, 48, 64, and 72 vCPUs, up to 576 GB of DDR5
memory. C4A machines are available in
[limited regions](https://docs.cloud.google.com/alloydb/docs/cluster-create#expandable-1).
For more information, see
[Considerations when using the C4A Axion-based machine series](https://docs.cloud.google.com/alloydb/docs/cluster-create#considerations-c4a).
This feature is [generally available](https://docs.cloud.google.com/products#product-launch-stages) (GA).

**Apigee API hub**

**API hub navigation update**

The **API hub** section is now moved to the top level of the Apigee left navigation menu. This change improves discoverability and access to the API hub features.

Updated Go client library. For more information, see [apihub: v0.2.0](https://github.com/googleapis/google-cloud-go/releases/tag/apihub/v0.2.0).

**Apigee APIM Operator**

**API hub navigation update**

The **API hub** section is now moved to the top level of the Apigee left navigation menu. This change improves discoverability and access to the API hub features.

**Apigee X**

**API hub navigation update**

The **API hub** section is now moved to the top level of the Apigee left navigation menu. This change improves discoverability and access to the API hub features.

**Assured Open Source Software**

Assured Open Source Software (Assured OSS) now supports Go packages. For more information, see [Download Go packages using direct repository access for the free tier](https://docs.cloud.google.com/assured-open-source-software/docs/download-go-packages).

**BigQuery**

Use the [BigQuery migration assessment for Informatica](https://docs.cloud.google.com/bigquery/docs/migration-assessment) to assess the complexity of migrating data from your Informatica platform to BigQuery. This feature is in [Preview](https://cloud.google.com/products/#product-launch-stages).

Gemini now recommends natural language prompts for you in the [SQL generation tool](https://docs.cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query). This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

When you use the [Data Science Agent](https://docs.cloud.google.com/bigquery/docs/colab-data-science-agent) in BigQuery, you can now use the Apache Spark or PySpark keywords in your prompt. The Data Science Agent is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud Composer**

New [Airflow builds](https://cloud.google.com/composer/docs/composer-versions#images-composer-3)
are available in Cloud Composer 3:

- [composer-3-airflow-2.10.5-build.14](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-10-5-build-14) (default)
- [composer-3-airflow-2.9.3-build.34](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-9-3-build-34)

New [images](https://cloud.google.com/composer/docs/composer-versions#images-composer-2)
are available in Cloud Composer 2:

- [composer-2.14.2-airflow-2.10.5](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-2-airflow-2-10-5) (default)
- [composer-2.14.2-airflow-2.9.3](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-2-airflow-2-9-3)

Fixed an issue where values of Airflow configuration options were evaluated
before being set. As a result, the actual value was set to the evaluated result.

Fixed Airflow logs not exporting to Cloud Logging because of a GKE version
mismatch between Airflow worker and GKE Control plane nodes.

**Dataproc**

New [Serverless for Apache Spark runtime versions](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/dataproc-serverless-versions):

- 1.2.61
- 2.2.61
- 2.3.12
- 3.0.0-RC4

**Gemini Enterprise**

**Google Agentspace: Interface updates**

- The LLM model selector has moved from the search bar to directly below the product logo in the top-left corner.
- The web grounding tool and source has been renamed _Google Search_ and _Enterprise web search,_ depending on the type of web grounding configured.
- The _Sources_ button in the search bar has been renamed _Data._
- The _Data_ menu (formerly _Sources_) now shows which sources are selected.

**Google Cloud Architecture Center**

(New guide) [RAG infrastructure for generative AI using Google Agentspace and Vertex AI](https://cloud.google.com/architecture/rag-genai-agentspace-vertexai): Design infrastructure for a generative AI application with retrieval-augmented generation (RAG) using Google Agentspace and Vertex AI.

**Google Cloud VMware Engine**

You can now use Privileged Access Manager (PAM) to accelerate the deletion of "soft deleted" private clouds. For more information, see the documentation on how to [delete a private cloud](https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-delete-private-cloud).

**Google Kubernetes Engine**

GKE now provisions fast-starting nodes, which have significantly lower startup time, in Autopilot mode for G2 nodes with NVIDIA L4 GPUs. Fast-starting nodes are in Public Preview for clusters in the Rapid channel, and are available on a best-effort basis when workloads use compatible configurations. For more information, see [About quicker workload startup with fast-starting nodes](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/fast-starting-nodes).

The accelerator-optimized A4X VM, an exascale platform based on [NVIDIA GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/), is now Generally Available on GKE. A4X is the first GPU VM to run on Arm with the NVIDIA GB200 Grace Blackwell Superchips. You can use A4X to run your large artificial intelligence (AI) models, machine learning (ML), and high performance computing (HPC) workloads.

The A4X machine type is available as `a4x-highgpu-4g` in the us-central1-a zone with the following GKE versions:

- For GKE Standard 1.32, use 1.32.8-gke.1108000 or later.
- For GKE Autopilot 1.33, use 1.33.4-gke.1036000 or later.

To create GKE clusters with A4X, see the following instructions:

- To quickly deploy production-ready clusters, see [Create an AI-optimized GKE cluster with default configuration](https://docs.cloud.google.com/ai-hypercomputer/docs/create/gke-ai-hypercompute).
- For precise customization or expansion of existing production GKE environments, see [Create a custom AI-optimized GKE cluster which uses A4X](https://docs.cloud.google.com/ai-hypercomputer/docs/create/gke-ai-hypercompute-custom-a4x).

#### (2025-R38) Version updates

- Version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2547000
 - 1.28.15-gke.2610000
 - 1.29.15-gke.1756000
 - 1.29.15-gke.1835000
 - 1.30.14-gke.1036000
 - 1.31.12-gke.1014000
 - 1.32.7-gke.1079000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R38) Version updates

- Version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1414000
 - 1.31.12-gke.1014000
 - 1.32.7-gke.1016000
 - 1.33.2-gke.1043000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R38) Version updates

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - [1.34.0-gke.1662000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1059000
 - 1.30.14-gke.1108000
 - 1.31.12-gke.1014000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
 - 1.33.4-gke.1134000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R38) Version updates

- Version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1036000
 - 1.31.12-gke.1014000
 - 1.32.7-gke.1079000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

#### (2025-R38) Version updates

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1414000
 - 1.32.7-gke.1016000
 - 1.33.2-gke.1043000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

#### (2025-R38) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- Version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - [1.34.0-gke.1662000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1059000
 - 1.30.14-gke.1108000
 - 1.31.12-gke.1014000
 - 1.32.8-gke.1026000
 - 1.33.4-gke.1036000
 - 1.33.4-gke.1134000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Regular channel

- Version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1036000
 - 1.31.12-gke.1014000
 - 1.32.7-gke.1079000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### Stable channel

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1414000
 - 1.32.7-gke.1016000
 - 1.33.2-gke.1043000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

### Extended channel

- Version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2547000
 - 1.28.15-gke.2610000
 - 1.29.15-gke.1756000
 - 1.29.15-gke.1835000
 - 1.30.14-gke.1036000
 - 1.31.12-gke.1014000
 - 1.32.7-gke.1079000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

### No channel

- Version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2630000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1851000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1150000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1110000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1170000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1245000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1414000
 - 1.31.12-gke.1014000
 - 1.32.7-gke.1016000
 - 1.33.2-gke.1043000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.

**Google SecOps**

**SecOps Labs**

This feature is in preview.

You can now configure and run Google SecOps Gemini and other intelligence _experiments_ without disrupting your existing production systems—and benefit from their output. The experiments comply with the Role-Based Access Control (RBAC) configuration of your environment, and they have streamlined configurations with clear actionable results and output.

For details, see [Use Gemini and other experiments in Google SecOps](https://docs.cloud.google.com/chronicle/docs/secops/google-secops-labs).

**Google SecOps SIEM**

**SecOps Labs**

This feature is in preview.

You can now configure and run Google SecOps Gemini and other intelligence _experiments_ without disrupting your existing production systems—and benefit from their output. The experiments comply with the Role-Based Access Control (RBAC) configuration of your environment, and they have streamlined configurations with clear actionable results and output.

For details, see [Use Gemini and other experiments in Google SecOps](https://docs.cloud.google.com/chronicle/docs/secops/google-secops-labs).

**Looker Studio**

**Looker Studio Explorer (beta) feature deprecation**

The Looker Studio Explorer (beta) feature is being deprecated and will no longer be available.

**NO ACTION is required**. Existing explorations that were created with the Explorer will be converted to reports automatically.

[Learn more about the deprecation timeline and details](https://cloud.google.com/looker/docs/studio/explorer-sunset).

**Hyperlinks and images are disabled for data sources that use Viewer's Credentials**

When you enable [Viewer's Credentials](https://cloud.google.com/looker/docs/studio/data-credentials-article#viewers-credentials) for a data source, Looker Studio won't render hyperlinks or images in dimensions from that data source.

This limitation does not apply if the report creator and the viewer are members of the same [team workspace](https://cloud.google.com/looker/docs/studio/about-team-workspaces).

**Treemap chart improvements**

Improvements to Treemap charts include the following:

- A new [**Fields** section in the **Setup** tab](https://cloud.google.com/looker/docs/studio/treemap-reference#fields) that lets report editors specify a dimension or a metric to use as the basis for chart coloring
- New [color options](https://cloud.google.com/looker/docs/studio/treemap-reference#color-by) that are based on the selection in the **Fields** section
- A new [**Border radius** setting](https://cloud.google.com/looker/docs/studio/treemap-reference#treemap) that lets report editors control the border radius of tree branches
- A new [**Label** section in the **Style** tab](https://cloud.google.com/looker/docs/studio/treemap-reference#treemap)

**\[Pro feature\] Number of scheduled reports increased to 200**

You can create a maximum of 200 schedules per Looker Studio Pro report.

**Partner connection launch update**

The following partner connectors have been added to the [Looker Studio Connector Gallery](https://lookerstudio.google.com/data):

- [HubSpot](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzLO9Joey9S8pWji3AEcDzMS9uNL_mEoeIk9-DVmnigCmRYFZZQ4EOs-vWQwHrWkytM) by Adzviser. Sources: Hubspot
- [Amazon Seller Central](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbw_WtmPOiq-SvHp8iyukc_tof6n9ln77qpYFnPFxLktTiNGruZPAq_DAqUZceUZIB167w) by Adzviser. Sources: Amazon
- [Amazon Ads](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzjoSyVodFAKjAGzL8OEPMRQz58veiyWlEhih2FoDvkE2bspkh-XpoOH_G-i_aEx7YoTw) by Adzviser. Sources: Amazon Ads

**Organization Policy**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Live Stream API resources. For more information, see [Use custom custom constraints](https://cloud.google.com/livestream/docs/custom-constraints).

**Resource Manager**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Live Stream API resources. For more information, see [Use custom custom constraints](https://cloud.google.com/livestream/docs/custom-constraints).

**Security Command Center**

Assured Open Source Software (Assured OSS) now supports Go packages. For more information,
see
[Download Go packages using direct repository access](https://docs.cloud.google.com/security-command-center/docs/aoss-download-go-packages).

## September 10, 2025

**AI Hypercomputer**

**Generally available**: The [accelerator-optimized A4X machine type](https://docs.cloud.google.com/ai-hypercomputer/docs/gpu#a4x), the first GPU VM to run on Arm, is available on AI Hypercomputer. The A4X machine series has the NVIDIA GB200 Grace Blackwell Superchips attached and runs on the NVIDIA GB200 NVL72 platform. Use this machine type to run your large artificial intelligence (AI) models and machine learning (ML) workloads. The A4X machine type is currently available in the `us-central1-a` zone.

**Generally available**: You can receive a notification when maintenance for an A4X reservation sub-block is scheduled, starts, or is completed. Additionally, you can now view and trigger maintenance for an A4X reservation sub-block. These features give you more control over maintenance for your A4X reservations, helping you minimize downtimes for your workloads. For more information, see [Manage host events across reservations](https://docs.cloud.google.com/ai-hypercomputer/docs/manage/host-events-reservations).

You can receive at least seven days of advance notice for unplanned hardware maintenance for a reservation. This feature helps you more proactively control disruptions to your workloads when unplanned maintenance is scheduled after a host error or faulty host report. For more information, see [Manage hardware emergency maintenance notifications](https://docs.cloud.google.com/ai-hypercomputer/docs/manage/host-events-reservations#emergency-notifications).

**Generally available**: You can use the following Cloud Monitoring metrics to monitor your A4X VMs, and help you identify and troubleshoot issues with your GPUs:

- NVLink runtime error
- Uncorrectable DRAM ECC errors
- Uncorrectable DRAM row remapping count
- Uncorrectable DRAM row remapping failed
- Uncorrectable PCIe errors
- Uncorrectable cache ECC errors

For more information, see [Monitor VMs and Slurm clusters](https://docs.cloud.google.com/ai-hypercomputer/docs/monitor).

**Generally available**: You can view and manage the topology of your A4X reservations, including sub-blocks. This feature helps you better understand the topology of the VMs in your workload to further minimize network latency, as well as understand the health of your reservation blocks or sub-blocks. For more information, see
[View reserved capacity](https://docs.cloud.google.com/ai-hypercomputer/docs/view-reserved-capacity).

**Generally available**: When you reserve capacity for creating VMs, you can specify the reservation operational mode for your reserved capacity. A reservation operational mode defines how your VMs behave after a host error or faulty host report, and it determines your level of visibility and control over the reservation's infrastructure. For more information, see [Reservation operational mode](https://docs.cloud.google.com/ai-hypercomputer/docs/create/review-configurations#reservation-operational-mode).

**Generally available**: When you reserve capacity for creating VMs, you can specify a maintenance scheduling type for your reservations. This feature helps you minimize downtimes by letting you specify whether you want to group VMs and have synchronized maintenance scheduling ( _grouped_), or loosely couple VMs have independent maintenance scheduling ( _independent_). For more information, see [Maintenance scheduling types](https://docs.cloud.google.com/ai-hypercomputer/docs/create/review-configurations#maintenance-scheduling-types).

**Access Approval**

Access Approval supports Chrome Enterprise Premium secure gateway in the GA stage.

**Access Transparency**

Access Transparency supports Chrome Enterprise Premium secure gateway in the GA stage.

**BigQuery**

You can [load files from Cloud Storage in BigQuery data preparations](https://docs.cloud.google.com/bigquery/docs/data-prep-get-suggestions#create-new-from-gcs). This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud Run**

You can deploy and configure a [multi-region service](https://cloud.google.com/run/docs/multiple-regions#deploy) from a single gcloud CLI command or by using a YAML or Terraform file (GA).

[Cloud Run Threat Detection](https://cloud.google.com/run/docs/securing/cloud-run-threat-detection) is available in [General Availability](https://cloud.google.com/products#product-launch-stages).

**Cloud Service Mesh**

1.26.4-asm.1 in-cluster Cloud Service Mesh already includes the fixes for these CVEs.

**1.25.4-asm.0 is now available for in-cluster Cloud Service Mesh.**

You can now download 1.25.4-asm.0 for in-cluster Cloud Service Mesh. It includes the features of [Istio 1.25.4](https://istio.io/latest/news/releases/1.25.x/announcing-1.25.4/) subject to the list of [supported features](https://cloud.google.com/service-mesh/v1.25/docs/supported-features-in-cluster). Cloud Service Mesh version 1.25.4-asm.0 uses envoy v1.33.8-dev.

For details on upgrading Cloud Service Mesh, see [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/v1.25/docs/upgrade/upgrade).

**1.24.6-asm.12 is now available for in-cluster Cloud Service Mesh.**

You can now download 1.24.6-asm.12 for in-cluster Cloud Service Mesh. It includes the features of [Istio 1.24.6](https://istio.io/latest/news/releases/1.24.x/announcing-1.24.6/) subject to the list of [supported features](https://cloud.google.com/service-mesh/v1.24/docs/supported-features-in-cluster). Cloud Service Mesh version 1.24.6-asm.12 uses envoy v1.33.8-dev.

For details on upgrading Cloud Service Mesh, see [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/v1.24/docs/upgrade/upgrade).

These patches address the following CVEs:

| | | | | |
| --- | --- | --- | --- | --- |
| CVE | Proxy | Control Plane | CNI | Distroless |
| [CVE-2025-32990](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-32990) | Yes | Yes | Yes | - |
| [CVE-2025-32988](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-32988) | Yes | Yes | Yes | - |
| [CVE-2025-40909](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-40909) | Yes | Yes | Yes | - |
| [CVE-2025-32989](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-32989) | Yes | Yes | Yes | - |
| [CVE-2025-47268](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-47268) | Yes | Yes | Yes | - |
| [CVE-2025-5702](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-5702) | Yes | Yes | Yes | - |
| [CVE-2025-6395](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-6395) | Yes | Yes | Yes | - |
| [CVE-2025-48964](http://people.ubuntu.com/~ubuntu-security/cve/CVE-2025-48964) | Yes | Yes | Yes | - |

**Cloud Storage**

Cloud Storage FUSE now supports buffered reads, which can improve sequential read performance for large files by two to five times. When enabled, Cloud Storage FUSE asynchronously prefetches parts of a file into an in-memory buffer, allowing subsequent reads to be served from the buffer instead of requiring network calls.

To learn more about buffered reads, see [Enable buffered reads](https://cloud.google.com/storage/docs/cloud-storage-fuse/performance#enable-buffered-reads).

**Compute Engine**

**Generally available**: The [accelerator-optimized A4X machine type](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines#a4x-vms), the first GPU VM to run on Arm, is available on Compute Engine. The A4X machine series has the NVIDIA GB200 Grace Blackwell Superchips attached and runs on the NVIDIA GB200 NVL72 platform. Use this machine type to run your large artificial intelligence (AI) models, machine learning (ML), and high performance computing (HPC) workloads. The A4X machine type is currently available in the `us-central1-a` zone.

**Document AI**

Custom Extractor version [`pretrained-foundation-model-v1.4-2025-02-05`](https://docs.cloud.google.com/document-ai/docs/processors-list#processor_cde) will no longer be accessible on **February 5, 2026**.

To avoid service disruptions, migrate to a later version such as
`pretrained-foundation-model-v1.5-2025-05-05` or `pretrained-foundation-model-v1.5-pro-2025-06-20`.
To learn more about the migration process, refer to our [Manage processor\
versions](https://docs.cloud.google.com/document-ai/docs/manage-processor-versions) documentation.

**Generative AI on Vertex AI**

**Vertex AI Agent Engine**

Agent Engine now supports the following features:

- Agent Engine **Code Execution**, now in Preview, lets your agent run code in an isolated sandbox environment. For more information, see [Code Execution](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/code-execution/overview).

- You can now develop, deploy, and use agents that support the **Agent-to-Agent (A2A) protocol** on Agent Engine. For more information, see [Develop an Agent2Agent agent](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/develop/a2a).

- Agent Engine now supports **bidirectional streaming**. For more information, see [Bidirectional streaming](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/bidirectional-streaming).

- The [Agent Engine page](https://console.cloud.google.com/vertex-ai/agents/agent-engines) in the Cloud Console UI now has a new **Memory Bank** tab for displaying and managing memories.


**Vertex AI Agent Engine**

In version `v1.112.0` of the Vertex AI SDK for Python, the `agent_engines` module has been refactored to a [client-based design](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview#migration). For information about updating your existing code to the new design, see the [Migration guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/agent-engine-migration).

**Google SecOps**

**View data retention start date**

You can now view the start date for your account's data retention period. A new, read-only page, **Data Retention**, is available under **SIEM Settings**. This page also shows the start date for your Google SecOps account's data retention period.

For more information, see [View data retention in your Google SecOps account](https://docs.cloud.google.com/chronicle/docs/about/data-retention).

**Google SecOps SIEM**

**View data retention start date**

You can now view the start date for your account's data retention period. A new, read-only page, **Data Retention**, is available under **SIEM Settings**. This page also shows the start date for your Google SecOps account's data retention period.

For more information, see [View data retention in your Google SecOps account](https://docs.cloud.google.com/chronicle/docs/about/data-retention).

**View data retention start date**

You can now view the start date for your account's data retention period. A new, read-only page, **Data Retention**, is available under **SIEM Settings**. This page also shows the start date for your Google SecOps account's data retention period.

For more information, see [View data retention in your Google SecOps account](https://docs.cloud.google.com/chronicle/docs/about/data-retention).

**Looker**

**Looker 25.16** is expected to include the following changes, features, and fixes:

- Expected Looker (original) deployment start: **Monday, September 15, 2025**

- Expected Looker (original) final deployment and download available: **Thursday, September 25, 2025**

- Expected Looker (Google Cloud core) deployment start: **Monday, September 15, 2025**

- Expected Looker (Google Cloud core) final deployment: **Monday, September 29, 2025**


Looker no longer supports connections to Firebolt.

Suggest queries now respect the concurrency limit in the connection configuration.

The Spanner JDBC Driver has been updated to version 2.32.1. This driver is used for connections to [Google Spanner](https://cloud.google.com/looker/docs/db-config-cloud-spanner).

The [Looker-Excel Connector](https://cloud.google.com/looker/docs/excel-connector) is now generally available. When your Looker admin enables the Looker-Excel Connector on the BI Connections admin page, Looker Explores display the Open in Excel option in the Explore gear menu. This option downloads the Explore results to a Windows PC in a format that Microsoft Excel recognizes.

The [Looker–Power BI Connector](https://cloud.google.com/looker/docs/powerbi-connector) is now supported for [customer-hosted Looker instances](https://cloud.google.com/looker/docs/customer-hosted-installation-steps) and for Looker (Google Cloud core) instances that use [private connections](https://cloud.google.com/looker/docs/looker-core-networking-options#private_ip_connections). **Note:** This item was added on September 19, 2025.

The [Looker–Tableau BI Connector](https://cloud.google.com/looker/docs/tableau-connector) is now supported for [customer-hosted Looker instances](https://cloud.google.com/looker/docs/customer-hosted-installation-steps) and for Looker (Google Cloud core) instances that use [private connections](https://cloud.google.com/looker/docs/looker-core-networking-options#private_ip_connections). **Note:** This item was added on September 19, 2025.

Looker 25.16 contains the following accessibility improvements:

- Improved keyboard navigation for embed folders.

- Added ARIA labels to filter drop-down menu items.

- Added ARIA labels to schedule options.

- Added focus rings to navigation links.

- Improved VoiceOver support for filter navigation.

- Added the ability for users to close modals by using the Esc key. Users will be prevented from closing modals this way if there are unsaved changes in the modal.


When you upload a p12 file to a database connection, Looker now checks that it is a valid file before completing the upload.

An issue has been fixed where adding multiple filters to the same field could cause filter conditions to overwrite each other. This feature now performs as expected.

An issue has been fixed where changing the size of a visualization could cause the visualization to flicker. This feature now performs as expected.

An issue has been fixed where users could enter color codes that were longer than six characters when they were updating custom color collections. This feature now performs as expected.

An issue has been fixed where Explore drill links would not open correctly if cookieless embed was enabled. This feature now performs as expected.

An issue has been fixed where generating a view inside a folder could fail if the folder's name contained special characters. This feature now performs as expected.

An issue has been fixed where generating an embed URL from a LookML dashboard could fail with the following error: `'models' param cannot be converted to an array of String`. This feature now performs as expected.

An issue has been fixed where loading JavaScript files for custom visualizations could take more than one second. This feature now performs as expected.

An issue has been fixed where non-admin users were unable to select a project when they added a connection. This feature now performs as expected.

An issue has been fixed where scheduled deliveries could fail with the following error message: `Async delivery failed due to errors Internal server error. [Google Cloud Storage] undefined`. This feature now performs as expected.

An issue has been fixed where subtotal rows could fail to appear in downloaded result sets. This feature now performs as expected.

An issue has been fixed where the OAuth client secret could not be updated in the Connections page. This feature now performs as expected.

An issue has been fixed where total references and row total references in table calculations could return the following error if there was no data: `Field either does not exist in the current query or is a measure.` This feature now performs as expected.

An issue has been fixed where updating a Spanner connection could fail to save changes. This feature now performs as expected.

An issue has been fixed where users with only the `embed_browse_spaces` permission could be incorrectly classified as Standard users instead of Viewer users. This feature now performs as expected.

An issue has been fixed where using the `matches_filter` function in custom filters could return an error. This feature now performs as expected.

An issue has been fixed where visualizations could render twice when they were first loaded on an Explore or a dashboard. This feature now performs as expected.

The Athena JDBC driver version has been downgraded from 2.2.1 to 2.1.5 to fix an issue with result set streaming. This feature now performs as expected. The Athena JDBC driver is used for connections to [Amazon Athena](https://cloud.google.com/looker/docs/db-config-amazon-athena).

Dashboards that are not configured to run on load no longer show past query results when you revisit the dashboard in the same browser session. You must click the Load button to run the queries again.

An issue has been fixed where the Collapse subtotal toggle on table visualizations was unresponsive. This feature now performs as expected.

An issue has been fixed where updating a customer-hosted instance could fail with the following error message: `Data import is in progress and some features will not be available`. This feature now performs as expected.

An issue has been fixed where SQL Runner could fail to return new results after running a second query. This feature now performs as expected.

A new Labs feature, Favoriting LookML Dashboards, enables LookML dashboards to be [marked as favorites](https://cloud.google.com/looker/docs/finding-content#navigating_to_content_in_folders) causing the LookML dashboards to appear on the Looker Favorites tab.

The Full Screen Visualizations Labs feature is now generally available. You can turn it on and off on the Admin - General page.

An issue has been fixed where updating the Host URL in the Admin - Settings page could fail to be saved. This feature now performs as expected.

An issue has been fixed where visualization templates could be edited by API users without the need for the `explore` permission.

Looker (Google Cloud core) 90-day trial instances are now available.

The Full Screen Visualizations feature is now generally available. You can turn it on and off on the Admin - General page.

**Oracle Database@Google Cloud**

For Autonomous Database Service, Oracle Database@Google Cloud supports region `northamerica-northeast1` (Montréal, Québec, Canada, North America).

For a full list of supported locations, see [Regional availability](https://docs.cloud.google.com/oracle/database/docs/available-configurations#regions)

**Resource Manager**

**Designate project environments with tags**: You can now use tags to visually distinguish projects based on their environment—such as production, staging, or development—directly within the Google Cloud console. This new visual indicator helps prevent errors and improves awareness when you're working in sensitive environments. For information, see [Designate project environments with tags](https://cloud.google.com/resource-manager/docs/creating-managing-projects#designate_project_environments_with_tags).

**Secure Source Manager**

Secure Source Manager is [compliant with the Health Insurance Portability and Accountability Act](https://cloud.google.com/security/compliance/hipaa) (HIPAA), and is also [FedRAMP High compliant](https://cloud.google.com/security/compliance/fedramp).

**Security Command Center**

[Cloud Run Threat Detection](https://docs.cloud.google.com/security-command-center/docs/cloud-run-threat-detection-overview)
is available in
[General Availability](https://cloud.google.com/products#product-launch-stages).

**Vertex AI**

**Vertex AI Agent Engine**

Agent Engine now supports the following features:

- Agent Engine **Code Execution**, now in Preview, lets your agent run code in an isolated sandbox environment. For more information, see [Code Execution](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/code-execution/overview).

- You can now develop, deploy, and use agents that support the **Agent-to-Agent (A2A) protocol** on Agent Engine. For more information, see [Develop an Agent2Agent agent](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/develop/a2a).

- Agent Engine now supports **bidirectional streaming**. For more information, see [Bidirectional streaming](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/bidirectional-streaming).

- The [Vertex AI Agent Engine page](https://console.cloud.google.com/vertex-ai/agents/agent-engines) in the Google Cloud console has a **Memory Bank** tab for displaying and managing memories.


**Vertex AI Agent Engine**

In version `v1.112.0` of the Vertex AI SDK for Python, the `agent_engines` module has been refactored to a [client-based design](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview#migration). For information about updating your existing code to the new design, see the [Migration guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/agent-engine-migration).

## September 09, 2025

**Agent Assist**

Agent assist offers [summarization automatic evaluation](https://cloud.google.com/agent-assist/docs/summarization-autoeval-guide) in preview. This feature evaluates the quality of AI-generated summaries based on the following three metrics:

- Accuracy
- Completeness
- Adherence

**Apigee APIM Operator**

On September 9, 2025, we released an updated version of Apigee (1-16-0-apigee-1).

| Bug ID | Description |
| --- | --- |
| **N/A** | **Updates to security infrastructure and libraries.** |

**Apigee X**

On September 9, 2025, we released an updated version of Apigee (1-16-0-apigee-1).

| Bug ID | Description |
| --- | --- |
| **N/A** | **Updates to security infrastructure and libraries.** |

**BigQuery**

The [batch](https://docs.cloud.google.com/bigquery/docs/batch-sql-translator) and [interactive translators](https://docs.cloud.google.com/bigquery/docs/interactive-sql-translator) now caches your metadata, which can improve latency when you run a SQL translation. This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

You can now perform [supervised tuning](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model#supervised_tuning) on a BigQuery ML [remote model](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) based on a Vertex AI `gemini-2.5-pro` or `gemini-2.5-flash-lite` model.

You can configure reusable, default Cloud resource connections in a project. [Default connections](https://docs.cloud.google.com/bigquery/docs/default-connections) are [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Cloud Data Fusion**

The Salesforce plugin version 1.7.0 is available in Cloud Data Fusion version 6.8.0 and later. This release includes the following change:

- Upgrade of Salesforce Bulk API V1 version from 62.0 to 64.0 ( [PLUGIN-1926](https://cdap.atlassian.net/browse/PLUGIN-1926)).

Salesforce has deprecated certain fields in the API version 64.0. Upgrading to Salesforce plugin version 1.7.0 might cause pipelines that use these fields, to fail. To ensure your pipelines continue to work, you must manually update your pipeline schema to either load a new schema or remove the deprecated fields. For more information, see [Prerequisites for upgrading to Salesforce plugin version 1.7.0](https://docs.cloud.google.com/data-fusion/docs/how-to/configure-salesforce-batch-source#upgrade-prereq).

**Cloud SQL for PostgreSQL**

The rollout of the following extension versions is complete:

**Extensions and plugins**

- `pg_ivm` is upgraded from 1.9 to 1.11.
- `pg_background` is upgraded from 1.2 to 1.3.
- `google_ml_integration` is upgraded from 1.4.2 to 1.4.3.

To use these versions of the extensions, update your instance to \[ `PostgreSQL version].R20250727.00_14`.
If you use a maintenance window, then the updates to the minor, extension, and plugin versions happen according to the timeframe that you set in the window. Otherwise, the updates occur within the next few weeks.

For more information on checking your maintenance version, see [Self-service maintenance](https://cloud.google.com/sql/docs/postgres/self-service-maintenance). To find your maintenance window or to manage maintenance updates, see [Find and set maintenance windows](https://cloud.google.com/sql/docs/postgres/set-maintenance-window).

**Cloud Service Mesh**

The managed Cloud Service Mesh rollouts [previously announced](https://cloud.google.com/service-mesh/docs/release-notes#August_12_2025) address the following vulnerabilities. While the managed data plane automatically updates Envoy Proxies by restarting workloads, you must manually restart any StatefulSets and Jobs.

**1.21.5-asm.55**

| Name | Envoy Proxy | Envoy Proxy distroless | Control plane |
| --- | --- | --- | --- |
| [CVE-2025-32462](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-32462) | Yes | - | - |
| [CVE-2025-4877](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4877) | Yes | - | - |
| [CVE-2025-3576](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-3576) | Yes | - | - |
| [CVE-2025-4802](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4802) | Yes | - | - |
| [CVE-2025-4878](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4878) | Yes | - | - |
| [CVE-2025-5318](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-5318) | Yes | - | - |
| [CVE-2025-6020](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-6020) | Yes | - | - |
| [CVE-2025-46836](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-46836) | Yes | - | - |
| [CVE-2025-4598](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4598) | Yes | - | - |
| [CVE-2024-56406](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2024-56406) | Yes | - | - |
| [CVE-2025-30258](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-30258) | Yes | - | - |
| [CVE-2025-5372](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-5372) | Yes | - | - |
| [CVE-2025-1372](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-1372) | Yes | - | - |
| [CVE-2025-1377](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-1377) | Yes | - | - |
| [CVE-2023-4039](https://security-tracker.debian.org/tracker/CVE-2023-4039) | - | Yes | - |

**1.20.8-asm.48**

| Name | Envoy Proxy | Envoy Proxy distroless | Control plane |
| --- | --- | --- | --- |
| [CVE-2025-32462](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-32462) | Yes | - | - |
| [CVE-2025-4877](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4877) | Yes | - | - |
| [CVE-2025-3576](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-3576) | Yes | - | - |
| [CVE-2025-4802](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4802) | Yes | - | - |
| [CVE-2025-4878](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4878) | Yes | - | - |
| [CVE-2025-5318](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-5318) | Yes | - | - |
| [CVE-2025-6020](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-6020) | Yes | - | - |
| [CVE-2025-46836](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-46836) | Yes | - | - |
| [CVE-2025-4598](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4598) | Yes | - | - |
| [CVE-2024-56406](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2024-56406) | Yes | - | - |
| [CVE-2025-30258](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-30258) | Yes | - | - |
| [CVE-2025-5372](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-5372) | Yes | - | - |
| [CVE-2025-1372](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-1372) | Yes | - | - |
| [CVE-2025-1377](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-1377) | Yes | - | - |

**1.19.10-asm.48**

| Name | Envoy Proxy | Envoy Proxy distroless | Control plane |
| --- | --- | --- | --- |
| [CVE-2025-32462](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-32462) | Yes | - | - |
| [CVE-2025-22872](https://github.com/advisories/GHSA-vvgc-356p-c3xw) | Yes | Yes | Yes |
| [CVE-2025-4877](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4877) | Yes | - | - |
| [CVE-2025-3576](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-3576) | Yes | - | - |
| [CVE-2025-4802](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4802) | Yes | - | - |
| [CVE-2025-4878](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4878) | Yes | - | - |
| [CVE-2025-5318](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-5318) | Yes | - | - |
| [CVE-2025-6020](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-6020) | Yes | - | - |
| [CVE-2025-46836](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-46836) | Yes | - | - |
| [CVE-2025-4598](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-4598) | Yes | - | - |
| [CVE-2024-56406](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2024-56406) | Yes | - | - |
| [CVE-2025-30258](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-30258) | Yes | - | - |
| [CVE-2025-5372](http://people.ubuntu.com/%7Eubuntu-security/cve/CVE-2025-5372) | Yes | - | - |

**Cluster Toolkit**

Cluster Toolkit version v1.65.0 is available. This release
includes expanded support for Managed Lustre on A4X instances and an improved
GPU network wait solution for A-family machine types. This version also
deprecates the use of Debian-based blueprints for A3 Mega GPUs. For a full list
of changes, please refer to the [release announcement on\
GitHub](https://github.com/GoogleCloudPlatform/cluster-toolkit/discussions/4632).

**Compute Engine**

Version `20250907.00` of the guest agent, which introduces the plugin-based
architecture to Enterprise Linux 8 operating systems, is now available. For more
information about the plugin-based architecture, see [Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

With this version, the plugin-based guest agent is now also available for the
following operating systems:

- Red Hat Enterprise Linux (RHEL) 8
- Rocky Linux 8
- CentOS Stream 8
- Oracle Linux 8
- AlmaLinux 8

Version `20250907.00` includes the following fixes for issues found in guest
agent version `20250901.00`:

- Corrects an issue in the OS Login module that was incorrectly handling
optional runtime systemd dependencies and causing an error log.
- Fixes a bug that could cause the metadata SSH key module to enter an infinite
loop when setting up SSH keys. This occurred if an initial setup attempt failed
and the metadata server returned the SSH keys in a different order on a
subsequent retry.

Hyperdisk Balanced High Availability disks are available in all regions.
Hyperdisk Balanced High Availability disks synchronously replicate disk data from one zone to another. Cross-zonal replication provides data protection in the unlikely event of a zonal outage. For more information, see [About Hyperdisk Balanced High Availability](https://docs.cloud.google.com/compute/docs/disks/hd-types/hyperdisk-balanced-ha).

**Preview:** Eight new organization policy constraints are available to help you
enforce security best practices for Compute Engine virtual machine (VM)
instances.

These [managed constraints](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints#managed-constraints)
simplify governance for common security scenarios and integrate with safe
rollout tools like
[dry-run](https://docs.cloud.google.com/resource-manager/docs/organization-policy/dry-run-policy)
and
[simulation](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies),
letting you test their impact before enforcement.

The new constraints are as follows:

- `compute.managed.disableNestedVirtualization`
- `compute.managed.disableSerialPortAccess`
- `compute.managed.disableSerialPortLogging`
- `compute.managed.disallowGlobalDns`
- `compute.managed.requireOsConfig`
- `compute.managed.requireOsLogin`
- `compute.managed.vmCanIpForward`
- `compute.managed.vmExternalIpAccess`

These constraints can evaluate metadata values at the [VM instance, project, or\
zonal level](https://cloud.google.com/compute/docs/metadata/overview#metadata-directories). For more information about these managed constraints, see [Managed\
Constraints](https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints#managed-constraints) in the Resource Manager documentation.

**Config Controller**

Config Controller now uses the following versions of its included products:

- Config Connector v1.134.0, [release notes](https://docs.cloud.google.com/config-connector/docs/release-notes#September_03_2025)

**Data Transfer Essentials**

General Availability release of Data Transfer Essentials.

[Data Transfer Essentials](https://docs.cloud.google.com/data-transfer-essentials/docs/overview) offers a cost-effective option for data transfer in intra-enterprise applications, while adhering to regulatory requirements.

**Document AI**

Document AI supports [two service tiers](https://docs.cloud.google.com/document-ai/quotas#service_tiers)
and associated quotas: provisioned and best effort tiers.

The base is **provisioned tier** quota, which provides 120 pages per minute for
Gemini 2.0 and 2.5 Flash LLM and 30 pages per minute for Gemini
2.5 Pro LLM.

If you require more volume, **best effort tier** quota provides 120 pages per
minute for Gemini 2.0 2.5 Flash and 60 pages per minute for
Gemini 2.5 Pro, and is only used once the provisioned quota has been
exhausted. This applies to quotas `BestEffortOnlineProcessDocumentPagesPerMinutePerProjectUS`,
and `EU`, and `best_effort_online_process_document_pages_us` and `eu` in the console.

Best effort can get up to 240 pages per minute for [custom data extractor\
models](https://docs.cloud.google.com/document-ai/docs/ce-with-genai)
v1.4 and v1.5 with a quota increase request (QIR). You can make a QIR by
contacting your sales team representative.

There is no service level agreement [(SLA)](https://cloud.google.com/document-ai/sla)
for best effort tier.

**Generative AI on Vertex AI**

[AI Singapore's SEA-LION V4 models](https://console.cloud.google.com/vertex-ai/publishers/aisingapore/model-garden/gemma-sea-lion-v4) are available through Model Garden. They are open models for Southeast Asian languages, built by leveraging Vertex Model Development Service for enhanced training efficiency and model accuracy.

[EmbeddingGemma](https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/embeddinggemma) and [DeepSeek-V3.1](https://console.cloud.google.com/vertex-ai/publishers/deepseek-ai/model-garden/deepseek-v3-1) models are available through Model Garden.

**Google Cloud Managed Service for Apache Kafka**

General availability: You can now use mutual TLS (mTLS) for certificate-based authentication with your Managed Service for Apache Kafka brokers. This feature is available for clusters created after June 24, 2025. For more information, see [Authentication types for Kafka brokers](https://docs.cloud.google.com/managed-service-for-apache-kafka/docs/authn-types-kafka).

**Guest Environment**

Version `20250907.00` of the guest agent, which introduces the plugin-based
architecture to Enterprise Linux 8 operating systems, is now available. For more
information about the plugin-based architecture, see [Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

With this version, the plugin-based guest agent is now also available for the
following operating systems:

- Red Hat Enterprise Linux (RHEL) 8
- Rocky Linux 8
- CentOS Stream 8
- Oracle Linux 8
- AlmaLinux 8

Version `20250907.00` includes the following fixes for issues found in guest
agent version `20250901.00`:

- Corrects an issue in the OS Login module that was incorrectly handling
optional runtime systemd dependencies and causing an error log.
- Fixes a bug that could cause the metadata SSH key module to enter an infinite
loop when setting up SSH keys. This occurred if an initial setup attempt failed
and the metadata server returned the SSH keys in a different order on a
subsequent retry.

**Organization Policy**

**Preview:** Eight new organization policy constraints are available to help you
enforce security best practices for Compute Engine virtual machine (VM)
instances.

These [managed constraints](https://cloud.google.com/resource-manager/docs/organization-policy/using-constraints#managed-constraints)
simplify governance for common security scenarios and integrate with safe
rollout tools like
[dry-run](https://cloud.google.com/resource-manager/docs/organization-policy/dry-run-policy)
and
[simulation](https://cloud.google.com/policy-intelligence/docs/test-organization-policies),
letting you test their impact before enforcement.

The new constraints are as follows:

- `compute.managed.disableNestedVirtualization`
- `compute.managed.disableSerialPortAccess`
- `compute.managed.disableSerialPortLogging`
- `compute.managed.disallowGlobalDns`
- `compute.managed.requireOsConfig`
- `compute.managed.requireOsLogin`
- `compute.managed.vmCanIpForward`
- `compute.managed.vmExternalIpAccess`

These constraints can evaluate metadata values at the [VM instance, project, or\
zonal level](https://cloud.google.com/compute/docs/metadata/overview#metadata-directories). For more information about these managed constraints, see [Managed\
Constraints](https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints#managed-constraints) in the Resource Manager documentation.

**Resource Manager**

**Preview:** Eight new organization policy constraints are available to help you
enforce security best practices for Compute Engine virtual machine (VM)
instances.

These [managed constraints](https://cloud.google.com/resource-manager/docs/organization-policy/using-constraints#managed-constraints)
simplify governance for common security scenarios and integrate with safe
rollout tools like
[dry-run](https://cloud.google.com/resource-manager/docs/organization-policy/dry-run-policy)
and
[simulation](https://cloud.google.com/policy-intelligence/docs/test-organization-policies),
letting you test their impact before enforcement.

The new constraints are as follows:

- `compute.managed.disableNestedVirtualization`
- `compute.managed.disableSerialPortAccess`
- `compute.managed.disableSerialPortLogging`
- `compute.managed.disallowGlobalDns`
- `compute.managed.requireOsConfig`
- `compute.managed.requireOsLogin`
- `compute.managed.vmCanIpForward`
- `compute.managed.vmExternalIpAccess`

These constraints can evaluate metadata values at the [VM instance, project, or\
zonal level](https://cloud.google.com/compute/docs/metadata/overview#metadata-directories). For more information about these managed constraints, see [Managed\
Constraints](https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints#managed-constraints) in the Resource Manager documentation.

**Vertex AI**

[EmbeddingGemma](https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/embeddinggemma) and [DeepSeek-V3.1](https://console.cloud.google.com/vertex-ai/publishers/deepseek-ai/model-garden/deepseek-v3-1) models are available through Model Garden.

[AI Singapore's SEA-LION V4 models](https://console.cloud.google.com/vertex-ai/publishers/aisingapore/model-garden/gemma-sea-lion-v4) are available through Model Garden. They are open models for Southeast Asian languages, built by leveraging Vertex AI Model Development Service for enhanced training efficiency and model accuracy.

## September 08, 2025

**Access Approval**

Image streaming is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Access Transparency**

Image streaming is generally available [(GA)](https://cloud.google.com/products#product-launch-stages).

**Apigee API hub**

**Enable and disable semantic search**

You can now enable and disable semantic search from the **API hub > Settings> Actions** page in the Google Cloud console.

For more information, see [Enable and disable semantic search](https://docs.cloud.google.com/apigee/docs/apihub/search-apis#enable-semantic-search).

**Automatic discovery of OpenAPI Spec from Apigee proxy resources**

API hub now automatically discovers and ingests valid OpenAPI specifications when they are included in an Apigee API proxy resource. This applies to all new and existing Apigee and Apigee hybrid runtime projects that are attached in API hub.

For more information, see [Auto-discovery of OpenAPI specs from Apigee proxies](https://docs.cloud.google.com/apigee/docs/apihub/auto-register-apigee-proxies#auto-oas-discovery).

**Deprecation of Vertex AI Extensions in API hub**

The Vertex AI Extensions feature is no longer supported in API hub as of **September 8, 2025**.

**Apigee Integrated Portal**

On September 8, 2025 we released a new version of the Apigee integrated portal.

Workforce Identity Federation users can now manage Integrated Portals using the Apigee Cloud console. This previous limitation has been removed from [Accessing features only available in the Classic Apigee UI](https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/workforce-identity-federation-apigee#accessing-features-only-available-in-the-classic-apigee-ui).

**Apigee UI**

On September 8, 2025 we released a new version of the Apigee integrated portal.

Workforce Identity Federation users can now manage Integrated Portals using the Apigee Cloud console. This previous limitation has been removed from [Accessing features only available in the Classic Apigee UI](https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/workforce-identity-federation-apigee#accessing-features-only-available-in-the-classic-apigee-ui).

**BigQuery**

You can now add tables and views as tasks to BigQuery pipelines. For more information, see [Add a pipeline task](https://docs.cloud.google.com/bigquery/docs/create-pipelines#add_a_pipeline_task). This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

When you use the [Data Science Agent](https://docs.cloud.google.com/bigquery/docs/colab-data-science-agent) in BigQuery, you can now use the `@` symbol to search for BigQuery tables in your project, and you can use the `+` symbol to search for files to upload. The Data Science Agent is in [Preview](https://cloud.google.com/products#product-launch-stages).

You can now include [table parameters](https://docs.cloud.google.com/bigquery/docs/table-functions#table_parameters) when you create a table-valued function (TVF). This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud Logging**

### Node.js

#### [11.2.1](https://github.com/googleapis/nodejs-logging/compare/v11.2.0...v11.2.1) (2025-09-03)

##### Bug Fixes

- **logging:** Specifying resourceNames should fetch logs only from those resources ( [#1597](https://github.com/googleapis/nodejs-logging/issues/1597)) ( [ff7899f](https://github.com/googleapis/nodejs-logging/commit/ff7899f5e91da6540d3f68476b2d9acd58ff0993))

**Cloud SQL for MySQL**

Cloud SQL read pools are now generally available and provide operational simplicity and scaling for your read workloads.

Read pools provide a single endpoint in front of up to 20 read pool nodes and automatically load balance traffic.

You can scale your read pool in several ways:

- **Scale in or out**: scale load balancing capacity horizontally by modifying the number of read pool nodes in the read pool. Each read pool supports up to 20 read pool nodes.
- **Scale up or down**: scale load balancing capacity vertically by modifying the machine type associated with a read pool node. Once defined, configuration is uniformly applied across each read pool node in the read pool.

For more information, see
[About read pools](https://cloud.google.com/sql/docs/mysql/about-read-pools).

You can have Cloud SQL create a [Private Service Connect](https://cloud.google.com/sql/docs/mysql/about-private-service-connect#psc-endpoint) endpoint automatically. You can use this endpoint to access Cloud SQL instances through a VPC network. For more information, see [Create a Private Service Connect endpoint automatically](https://cloud.google.com/sql/docs/mysql/configure-private-service-connect#create-endpoint-automatically).

This feature is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Cloud SQL for PostgreSQL**

Cloud SQL read pools are now generally available and provide operational simplicity and scaling for your read workloads.

Read pools provide a single endpoint in front of up to 20 read pool nodes and automatically load balance traffic.

You can scale your read pool in several ways:

- **Scale in or out**: scale load balancing capacity horizontally by modifying the number of read pool nodes in the read pool. Each read pool supports up to 20 read pool nodes.
- **Scale up or down**: scale load balancing capacity vertically by modifying the machine type associated with a read pool node. Once defined, configuration is uniformly applied across each read pool node in the read pool.

For more information, see
[About read pools](https://cloud.google.com/sql/docs/postgres/about-read-pools).

You can have Cloud SQL create a [Private Service Connect](https://cloud.google.com/sql/docs/postgres/about-private-service-connect#psc-endpoint) endpoint automatically. You can use this endpoint to access Cloud SQL instances through a VPC network. For more information, see [Create a Private Service Connect endpoint automatically](https://cloud.google.com/sql/docs/postgres/configure-private-service-connect#create-endpoint-automatically).

This feature is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Cloud SQL for SQL Server**

You can have Cloud SQL create a [Private Service Connect](https://cloud.google.com/sql/docs/sqlserver/about-private-service-connect#psc-endpoint) endpoint automatically. You can use this endpoint to access Cloud SQL instances through a VPC network. For more information, see [Create a Private Service Connect endpoint automatically](https://cloud.google.com/sql/docs/sqlserver/configure-private-service-connect#create-endpoint-automatically).

This feature is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Container Optimized OS**

### cos-dev-129-19271-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.43](https://cos.googlesource.com/third_party/kernel/+/e342d60a146658d84ddceee66940ed6686f19d93) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19271.0.0/lakitu/gpu_driver_versions.textproto) |

Added kernel support for bare-metal on the NVIDIA Grace platform.

Updated the Linux kernel to v6.12.43.

Added iRDMA support in the Linux kernel.

Enabled dynamic vlan configuration for non-primary NICs.

Added TDX RTMR support.

Disabled DNSSEC by default for COS TPU VMs.

Added IPv6 support for machines using the IDPF driver.

Upgraded sys-auth/pambase to v20250826.

Upgraded app-admin/google-guest-configs to v20250826.00.

Upgraded app-admin/google-guest-configs to v20250818.00.

Installed app-misc/c\_rehash.

Upgraded chromeos-base/google-breakpad to v2025.08.18.161925-r245.

Upgraded sys-apps/file to v5.46-r3.

Upgraded sys-apps/hwdata to v0.398.

Fixed an issue where cpusets cgroups did not work with
cgroup v1 enabled.

Fixed CVE-2025-6052 in dev-libs/glib.

Runtime sysctl changes:

- Changed: fs.file-max: 811419 -> 811510

### cos-beta-125-19216-0-38

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.41](https://cos.googlesource.com/third_party/kernel/+/15fd269cbaf8aa5f8f789db43e9a49c81fc9f3ab) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.38/lakitu/gpu_driver_versions.textproto) |

Added NVIDIA GPU driver's R580 branch. Updated the LATEST GPU driver label to version 580.65.06.

Disabled network management by the google-guest-agent.

Fixed CVE-2025-38676 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811504 -> 811507

### cos-117-18613-339-56

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/834e8ff60aef5342c81ec8c298c3f054111c4988) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.56/lakitu/gpu_driver_versions.textproto) |

Fixed CVE-2025-38351 in the Linux kernel.

Fixed CVE-2025-38676 in the Linux kernel.

Fixed CVE-2025-38322 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811812 -> 811749

### cos-113-18244-448-39

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.144](https://cos.googlesource.com/third_party/kernel/+/7415e491350efbbbae38329dd16ecd79204ebe04) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.39/lakitu/gpu_driver_versions.textproto) |

Fixed CVE-2025-38676 in the Linux kernel.

Fixed CVE-2025-38322 in the Linux kernel.

Fixed CVE-2024-58240 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812049 -> 812017

### cos-109-17800-570-43

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.143](https://cos.googlesource.com/third_party/kernel/+/251d4a8789b175c70dd0bc30d661571ca4535092) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/17800.570.43/lakitu/gpu_driver_versions.textproto) |

Fixed CVE-2025-38676 in the Linux kernel.

Fixed CVE-2025-38322 in the Linux kernel.

Fixed CVE-2024-58240 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812262 -> 812270

### cos-121-18867-199-56

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/a87b591aba20e05799cce15bd37bcaeb7adc682e) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.56/lakitu/gpu_driver_versions.textproto) |

Upgraded sys-apps/file to v5.46-r3.

Fixed CVE-2025-38351 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811774 -> 811788

**Dataflow**

Dataflow now supports using [secure tags](https://cloud.google.com/firewall/docs/tags-firewalls-overview) to set firewall rules on worker VMs. For more information, see [Use secure tags with Dataflow](https://cloud.google.com/dataflow/docs/guides/routes-firewall#secure_tags).

**Dataform**

You can now [update an incremental table schema without a full table refresh](https://docs.cloud.google.com/dataform/docs#change-schema-without-refresh). This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Dataproc**

Announcing the [Preview release](https://cloud.google.com/products#product-launch-stages) of [Dataproc on Compute Engine image version 3.0.0-RC1](https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-release-3.0):

- Spark 4.0.0
- Hadoop 3.4.1
- Hive 4.1.0
- Tez 0.10.5
- Cloud Storage Connector 3.1.4
- Conda 24.11
- Java 17
- Python 3.11
- R 4.3
- Scala 2.13

Announcing the [Preview release](https://cloud.google.com/products#product-launch-stages) of [Serverless for Apache Spark 3.0.0-RC3 runtime](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/spark-runtime-3.0):

- Spark 4.0.0
- BigQuery Spark Connector 0.42.3
- Cloud Storage Connector 3.1.5
- Conda 25.3.0
- Java 21
- Python 3.12
- R 4.4
- Scala 2.13

New [Dataproc on Compute Engine subminor image versions](https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-version-clusters):

- 2.3.11-debian12, 2.3.11-ubuntu22, 2.3.11-ubuntu22-arm, 2.3.11-ml-ubuntu22, 2.3.11-rocky9

**Generative AI on Vertex AI**

**Veo video generation**

Veo 3 support for short-duration videos is [generally available](https://cloud.google.com/products#product-launch-stages). You can use Veo 3 to create 4, 6, or 8 second videos. For more information, see the following:

- [Generate videos with Veo on Vertex AI from text prompts](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-text)
- [Generate videos with Veo on Vertex AI from an image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-an-image)
- [Veo on Vertex AI video generation API](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/veo-video-generation)

**Google Kubernetes Engine**

Starting with GKE version 1.33.4-gke.1036000, `ComputeClass` supports the following new `sysctls` configurations:

- kernel.shmmni
- kernel.shmmax
- kernel.shmall
- net.core.rmem\_default
- net.netfilter.nf\_conntrack\_max
- net.netfilter.nf\_conntrack\_buckets
- net.netfilter.nf\_conntrack\_tcp\_timeout\_close\_wait
- net.netfilter.nf\_conntrack\_tcp\_timeout\_time\_wait
- net.netfilter.nf\_conntrack\_tcp\_timeout\_time\_wait
- net.netfilter.nf\_conntrack\_acct
- vm.dirty\_background\_ratio
- vm.dirty\_writeback\_centisecs
- vm.overcommit\_memory
- vm.overcommit\_ratio
- vm.vfs\_cache\_pressure
- fs.aio-max-nr
- fs.file-max
- fs.inotify.max\_user\_instances
- fs.inotify.max\_user\_watches
- fs.nr\_open

For more information, see the [ComputeClass CRD reference](https://docs.cloud.google.com/kubernetes-engine/docs/reference/crds/computeclass#sysctls).

**Google SecOps**

**New parser documentation now available**

New parser documentation is available to help you ingest and normalize logs from the following sources:

[Collect Akamai Cloud Monitor logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/akamai-cm) [Collect Akamai DataStream 2 logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/akamai-ds2) [Collect Aware audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aware-audit) [Collect AWS API Gateway access logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aws-api-gateway) [Collect AWS VPC Transit Gateway flow logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aws-vpc-tgflow) [Collect Bitwarden Enterprise event logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/bitwarden-ent-event) [Collect Box Collaboration JSON logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/box-collaboration-json) [Collect Censys logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/censys) [Collect Code42 Incydr core datasets](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/code42-incydr) [Collect CSV Custom IOC files](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/csv-custom-ioc) [Collect Deep Instinct EDR logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/deep-ins-edr) [Collect DigiCert audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/digicert-audit) [Collect DomainTools Iris Investigate results](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/dt-iris-investigate) [Collect Duo administrator logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-admin) [Collect Duo authentication logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-auth) [Collect Duo entity context logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-entity) [Collect Google Cloud Abuse Events logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/gcp-abuse-events) [Collect Harness IO audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/harness-io-audit) [Collect HPE Aruba Networking Central logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/hpe-anc) [Collect Jamf Pro context logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/jamf-pro-context) [Collect PingOne Advanced Identity Cloud logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/pingone-advanced-identity) [Collect Slack audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/slack-audit) [Collect Snyk group-level audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snyk-group-audit) [Collect Snyk group-level audit and issues logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snyk-group-issues) [Collect Venafi Zero Touch PKI logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/venafi-ztpki) [Collect Veritas NetBackup logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/veritas-netbackup) [Collect VMware AirWatch logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-airwatch) [Collect VMware Avi Load Balancer WAF logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-avilb-waf) [Collect VMware Horizon logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-horizon) [Collect VMware VeloCloud SD-WAN logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-velocloud-sdwan) [Collect Zoom operation logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/zoom-operations)

**Google SecOps SIEM**

**New parser documentation now available**

New parser documentation is available to help you ingest and normalize logs from the following sources:

[Collect Akamai Cloud Monitor logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/akamai-cm) [Collect Akamai DataStream 2 logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/akamai-ds2) [Collect Aware audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aware-audit) [Collect AWS API Gateway access logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aws-api-gateway) [Collect AWS VPC Transit Gateway flow logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aws-vpc-tgflow) [Collect Bitwarden Enterprise event logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/bitwarden-ent-event) [Collect Box Collaboration JSON logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/box-collaboration-json) [Collect Censys logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/censys) [Collect Code42 Incydr core datasets](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/code42-incydr) [Collect CSV Custom IOC files](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/csv-custom-ioc) [Collect Deep Instinct EDR logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/deep-ins-edr) [Collect DigiCert audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/digicert-audit) [Collect DomainTools Iris Investigate results](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/dt-iris-investigate) [Collect Duo administrator logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-admin) [Collect Duo authentication logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-auth) [Collect Duo entity context logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-entity) [Collect Google Cloud Abuse Events logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/gcp-abuse-events) [Collect Harness IO audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/harness-io-audit) [Collect HPE Aruba Networking Central logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/hpe-anc) [Collect Jamf Pro context logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/jamf-pro-context) [Collect PingOne Advanced Identity Cloud logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/pingone-advanced-identity) [Collect Slack audit logs](https://cloud.google.com/chronicle/docs/ingestion/default-parsers/slack-audit) [Collect Snyk group-level audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snyk-group-audit) [Collect Snyk group-level audit and issues logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snyk-group-issues) [Collect Venafi Zero Touch PKI logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/venafi-ztpki) [Collect Veritas NetBackup logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/veritas-netbackup) [Collect VMware AirWatch logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-airwatch) [Collect VMware Avi Load Balancer WAF logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-avilb-waf) [Collect VMware Horizon logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-horizon) [Collect VMware VeloCloud SD-WAN logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-velocloud-sdwan) [Collect Zoom operation logs](https://cloud.google.com/chronicle/docs/ingestion/default-parsers/zoom-operations)

**New parser documentation now available**

New parser documentation is available to help you ingest and normalize logs from the following sources:

[Collect Akamai Cloud Monitor logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/akamai-cm) [Collect Akamai DataStream 2 logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/akamai-ds2) [Collect Aware audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aware-audit) [Collect AWS API Gateway access logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aws-api-gateway) [Collect AWS VPC Transit Gateway flow logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/aws-vpc-tgflow) [Collect Bitwarden Enterprise event logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/bitwarden-ent-event) [Collect Box Collaboration JSON logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/box-collaboration-json) [Collect Censys logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/censys) [Collect Code42 Incydr core datasets](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/code42-incydr) [Collect CSV Custom IOC files](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/csv-custom-ioc) [Collect Deep Instinct EDR logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/deep-ins-edr) [Collect DigiCert audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/digicert-audit) [Collect DomainTools Iris Investigate results](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/dt-iris-investigate) [Collect Duo administrator logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-admin) [Collect Duo authentication logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-auth) [Collect Duo entity context logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/duo-entity) [Collect Google Cloud Abuse Events logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/gcp-abuse-events) [Collect Harness IO audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/harness-io-audit) [Collect HPE Aruba Networking Central logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/hpe-anc) [Collect Jamf Pro context logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/jamf-pro-context) [Collect PingOne Advanced Identity Cloud logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/pingone-advanced-identity) [Collect Slack audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/slack-audit) [Collect Snyk group-level audit logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snyk-group-audit) [Collect Snyk group-level audit and issues logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/snyk-group-issues) [Collect Venafi Zero Touch PKI logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/venafi-ztpki) [Collect Veritas NetBackup logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/veritas-netbackup) [Collect VMware AirWatch logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-airwatch) [Collect VMware Avi Load Balancer WAF logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-avilb-waf) [Collect VMware Horizon logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-horizon) [Collect VMware VeloCloud SD-WAN logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/vmware-velocloud-sdwan) [Collect Zoom operation logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/zoom-operations)

**Model Armor**

The Model Armor monitoring dashboard provides a centralized view to track interactions and violations within your projects. This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages). For more information, see [View the monitoring dashboard](https://cloud.google.com/security-command-center/docs/model-armor-monitoring-dashboard).

**Organization Policy**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Cloud Deploy resources. For more information, see [Use custom organization policies](https://cloud.google.com/deploy/docs/custom-org-policy).

**Pub/Sub**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [pubsub/apiv1](https://github.com/googleapis/google-cloud-go/tree/main/pubsub/apiv1)

#### [2.0.1](https://github.com/googleapis/google-cloud-go/compare/pubsub/v2/v2.0.0...pubsub/v2/v2.0.1) (2025-09-03)

##### Bug Fixes

- **pubsub/v2:** Update flowcontrol metrics even when disabled ( [#12590](https://github.com/googleapis/google-cloud-go/issues/12590)) ( [c153495](https://github.com/googleapis/google-cloud-go/commit/c1534952c4a6c3a52dd9e3aab295d27d4107016c))

##### Documentation

- **pubsub/v2:** Move wiki to package doc ( [#12605](https://github.com/googleapis/google-cloud-go/issues/12605)) ( [3de795e](https://github.com/googleapis/google-cloud-go/commit/3de795ecaf1782df76d9ac49499988369601d334))

#### [1.50.1](https://github.com/googleapis/google-cloud-go/compare/pubsub/v1.50.0...pubsub/v1.50.1) (2025-09-04)

##### Bug Fixes

- **pubsub/v2:** Update flowcontrol metrics even when disabled ( [#12590](https://github.com/googleapis/google-cloud-go/issues/12590)) ( [c153495](https://github.com/googleapis/google-cloud-go/commit/c1534952c4a6c3a52dd9e3aab295d27d4107016c))

##### Documentation

- **pubsub:** Update migration docs with seek ( [#12642](https://github.com/googleapis/google-cloud-go/issues/12642)) ( [40538c3](https://github.com/googleapis/google-cloud-go/commit/40538c3a8cbbd9a54deb6cdb204809d487aef21b))

**Resource Manager**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Cloud Deploy resources. For more information, see [Use custom organization policies](https://cloud.google.com/deploy/docs/custom-org-policy).

**Security Command Center**

The Model Armor monitoring dashboard provides a centralized view to
track interactions and violations within your projects. This feature is
available in [Preview](https://cloud.google.com/products#product-launch-stages).
For more information, see
[View the monitoring dashboard](https://docs.cloud.google.com/security-command-center/docs/model-armor-monitoring-dashboard).

Multiple pages in Security Command Center Premium have been improved:

- The [Risk overview](https://docs.cloud.google.com/security-command-center/docs/assess-risk#threats) page is enhanced to
provide a view of threats, vulnerabilities, and misconfigurations.
- The
[Findings page](https://docs.cloud.google.com/security-command-center/docs/review-manage-findings#edit-finding-query)
includes predefined filter views for vulnerabilities and identity findings.
- Information previously on the Threats page is available in the
[Threats dashboard](https://docs.cloud.google.com/security-command-center/docs/assess-risk#threats) on the Risk
overview page.
- Information previously on the Vulnerabilities page is now available on the
[Vulnerabilities dashboard](https://docs.cloud.google.com/security-command-center/docs/assess-risk#vulnerabilities) on
the Risk overview page.

**Sensitive Data Protection**

Fixed the issue preventing Sensitive Data Protection from detecting sensitive data in the headers and footers of certain rich document types.

## September 07, 2025

**Google SecOps**

**Advanced job scheduling**

The job scheduling functionality has been enhanced with advanced options. This functionality provides more precise control and flexible, calendar-like scheduling for your scripts.

For more information, see [Configure a new job with advanced scheduling](https://docs.cloud.google.com/chronicle/docs/soar/respond/jobs-scheduler/writing-jobs#advanced-scheduling).

**Use custom fields in the Close Case dialog**

Administrators can now add custom fields to the **Close Case** dialog. This new functionality provides a more streamlined workflow and replaces the **Dynamic Fields** feature.

For more information, see [Use custom fields in the Close Case dialog](https://docs.cloud.google.com/chronicle/docs/soar/investigate/working-with-cases/custom-fields-in-case-closure).

**Google SecOps SIEM**

**Advanced job scheduling**

The job scheduling functionality has been enhanced with advanced options. This functionality provides more precise control and flexible, calendar-like scheduling for your scripts.

For more information, see [Configure a new job with advanced scheduling](https://docs.cloud.google.com/chronicle/docs/soar/respond/jobs-scheduler/writing-jobs#advanced-scheduling).

**Use custom fields in the Close Case dialog**

Administrators can now add custom fields to the **Close Case** dialog. This new functionality provides a more streamlined workflow and replaces the **Dynamic Fields** feature.

For more information, see [Use custom fields in the Close Case dialog](https://docs.cloud.google.com/chronicle/docs/soar/investigate/working-with-cases/custom-fields-in-case-closure).

Release 6.3.60 is being rolled out to the first phase of regions, as outlined in our [Google SecOps release plan](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains the following features:

**Advanced job scheduling**

The job scheduling functionality has been enhanced with advanced options. This functionality provides more precise control and flexible, calendar-like scheduling for your scripts.

For more information, see [Configure a new job with advanced scheduling](https://docs.cloud.google.com/chronicle/docs/soar/respond/jobs-scheduler/writing-jobs#advanced-scheduling).

**Use custom fields in the Close Case dialog**

Administrators can now add custom fields to the **Close Case** dialog. This new functionality provides a more streamlined workflow and replaces the **Dynamic Fields** feature.

For more information, see [Use custom fields in the Close Case dialog](https://docs.cloud.google.com/chronicle/docs/soar/investigate/working-with-cases/custom-fields-in-case-closure).

**Google SecOps SOAR**

Release 6.3.60 is being rolled out to the first phase of regions, as outlined in our [Google SecOps release plan](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains the following features:

**Advanced job scheduling**

The job scheduling functionality has been enhanced with advanced options. This functionality provides more precise control and flexible, calendar-like scheduling for your scripts.

For more information, see [Configure a new job with advanced scheduling](https://docs.cloud.google.com/chronicle/docs/soar/respond/jobs-scheduler/writing-jobs#advanced-scheduling).

**Use custom fields in the Close Case dialog**

Administrators can now add custom fields to the **Close Case** dialog. This new functionality provides a more streamlined workflow and replaces the **Dynamic Fields** feature.

For more information, see [Use custom fields in the Close Case dialog](https://docs.cloud.google.com/chronicle/docs/soar/investigate/working-with-cases/custom-fields-in-case-closure).

## September 06, 2025

**Google SecOps SIEM**

[Release 6.3.59](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#August_31_2025) is now available for all regions.

**Google SecOps SOAR**

[Release 6.3.59](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#August_31_2025) is now available for all regions.

## September 05, 2025

**Assured Workloads**

The [Data Boundary for Impact Level 4 (IL4)](https://docs.cloud.google.com/assured-workloads/docs/control-packages#il4) supports the following products:

- External passthrough Network Load Balancer
- Identity-Aware Proxy (IAP)
- Internal passthrough Network Load balancer
- Regional external Application Load Balancer
- Regional external proxy Network Load Balancer
- Regional internal Application Load Balancer
- Regional internal proxy Network Load Balancer
- Speech-to-Text

The [Data Boundary for Impact Level 5 (IL5)](https://docs.cloud.google.com/assured-workloads/docs/control-packages#il5) now supports the following products:

- External passthrough Network Load Balancer
- Identity-Aware Proxy (IAP)
- Internal passthrough Network Load balancer
- Regional external Application Load Balancer
- Regional external proxy Network Load Balancer
- Regional internal Application Load Balancer
- Regional internal proxy Network Load Balancer
- Speech-to-Text

See [Supported products by control package](https://docs.cloud.google.com/assured-workloads/docs/supported-products) for more information.

The [IRS 1075 control package](https://docs.cloud.google.com/assured-workloads/docs/control-packages#irs-1075) supports the following products:

- App Hub
- Cloud Asset Inventory
- Cloud Deploy
- Database Center
- Key Access Justifications
- Model Armor
- Network Connectivity Center
- Vertex AI Batch prediction
- Vertex AI Model Monitoring
- Vertex AI Model Registry
- Vertex AI Online prediction
- Vertex AI Pipelines
- Vertex AI Training
- Web Risk
- Workforce Identity Federation

**Cloud Database Migration Service**

Database Migration Service for heterogeneous Oracle and SQL Server migrations now supports table-level observability features. In addition to metrics aggregated for the whole database, you can now monitor the migration progress individually for each table. For more information, see the monitoring pages for your scenario:

- [Migration job metrics for Oracle to Cloud SQL for PostgreSQL](https://docs.cloud.google.com/database-migration/docs/oracle-to-postgresql/migration-job-metrics)
- [Migration job metrics for Oracle to AlloyDB for PostgreSQL](https://docs.cloud.google.com/database-migration/docs/oracle-to-alloydb/migration-job-metrics)
- [Migration job metrics for SQL Server to Cloud SQL for PostgreSQL](https://docs.cloud.google.com/database-migration/docs/sqlserver-to-csql-pgsql/migration-job-metrics)
- [Migration job metrics for SQL Server to AlloyDB for PostgreSQL](https://docs.cloud.google.com/database-migration/docs/sqlserver-to-alloydb/migration-job-metrics)

**Dataproc**

New [Dataproc Serverless for Spark runtime versions:](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/dataproc-serverless-versions)

- 1.2.60
- 2.2.60
- 2.3.11

**Gemini Enterprise**

**Google NotebookLM Enterprise: Notebook creation and management using the API (GA)**

Use standalone APIs to programmatically create and manage your notebooks. For more information, see [Create and manage notebooks using the API](https://cloud.google.com/agentspace/notebooklm-enterprise/docs/api-notebooks).

**Google SecOps**

**Advanced filtering in alerts and search results**

You can now filter alerts and search results by any field in the detection object. This update provides more granular control over your queries, letting you filter by nested fields from events and entities within a detection.

**Google SecOps SIEM**

**Advanced filtering in alerts and search results**

You can now filter alerts and search results by any field in the detection object. This update provides more granular control over your queries, letting you filter by nested fields from events and entities within a detection.

**Advanced filtering in alerts and search results**

You can now filter alerts and search results by any field in the detection object. This update provides more granular control over your queries, letting you filter by nested fields from events and entities within a detection.

**NetApp Volumes**

The auto-tiering feature for the Flex service level is now generally available for custom-performance Flex zonal pools. For more information, see [Manage auto-tiering](https://cloud.google.com/netapp/volumes/docs/configure-and-use/volumes/manage-auto-tiering).

**Retail API**

**Vertex AI Search for commerce: Conversational product filtering**

As part of Search for commerce's Guided search package, `ConversationalSearchSpec` sits on top of the Vertex AI Search for commerce. When coverage parameters are met, Search for commerce users can enable this feature in the console or by setting the `followup_conversation_requested` flag to `true` in the search service interface. Conversational product filtering uses an LLM-generated question for each catalog attribute where `allowed_in_conversation` field is enabled.

For more information, see [Conversational product filtering](https://cloud.google.com/retail/docs/conversational-filtering).

## September 04, 2025

**AlloyDB for PostgreSQL**

[Parameterized secure views](https://cloud.google.com/alloydb/docs/parameterized-secure-views-overview) in AlloyDB for PostgreSQL enhance data security and row access control while using SQL, providing a new secure interface for application developers. Access to this [Preview](https://cloud.google.com/products#product-launch-stages) feature no longer requires a signup.

[AlloyDB AI natural language](https://cloud.google.com/alloydb/docs/ai/natural-language-overview)
delivers secure and accurate responses for
application end user natural language questions. Natural language offers
fragment-based templates, autogenerated concept types, and SQL summaries.
Access to this [Preview](https://cloud.google.com/products#product-launch-stages)
feature no longer requires a signup.

**Apigee APIM Operator**

On September 4, 2025, we released an updated version of Apigee.

**Apigee policies for LLM/GenAI workloads are Generally Available (GA)**

Four new Apigee policies supporting LLM/GenAI workloads are now [GA](https://cloud.google.com/products#product-launch-stages):

- [SemanticCacheLookup policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-lookup-policy)
- [SemanticCachePopulate policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-populate-policy)
- [SanitizeUserPrompt](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy)
- [SanitizeModelResponse](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy)

The Apigee semantic caching policies enable intelligent response reuse based on semantic similarity. Using these policies in your Apigee API proxies can minimize redundant backend API calls, reduce latency, and lower operational costs. With this release, the semantic caching policies support URL templating, enabling the use of variables for AI model endpoint values.

The Model Armor policies protect your AI applications by sanitizing user prompts to and responses from large language models (LLMs). Using these policies in your Apigee API proxies can mitigate the risks associated with LLM usage by leveraging Model Armor to detect prompt injection, prevent jailbreak attacks, apply responsible AI filters, filter malicious URLs, and protect sensitive data.

For more information on using these policies in your Apigee API proxies, see:

- [Get started with semantic caching policies](https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/using-semantic-caching-policies)
- [Get started with Apigee Model Armor policies](https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/using-model-armor-policies)

**Apigee X**

On September 4, 2025, we released an updated version of Apigee.

**Apigee policies for LLM/GenAI workloads are Generally Available (GA)**

Four new Apigee policies supporting LLM/GenAI workloads are now [GA](https://cloud.google.com/products#product-launch-stages):

- [SemanticCacheLookup policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-lookup-policy)
- [SemanticCachePopulate policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-populate-policy)
- [SanitizeUserPrompt](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy)
- [SanitizeModelResponse](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy)

The Apigee semantic caching policies enable intelligent response reuse based on semantic similarity. Using these policies in your Apigee API proxies can minimize redundant backend API calls, reduce latency, and lower operational costs. With this release, the semantic caching policies support URL templating, enabling the use of variables for AI model endpoint values.

The Model Armor policies protect your AI applications by sanitizing user prompts to and responses from large language models (LLMs). Using these policies in your Apigee API proxies can mitigate the risks associated with LLM usage by leveraging Model Armor to detect prompt injection, prevent jailbreak attacks, apply responsible AI filters, filter malicious URLs, and protect sensitive data.

For more information on using these policies in your Apigee API proxies, see:

- [Get started with semantic caching policies](https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/using-semantic-caching-policies)
- [Get started with Apigee Model Armor policies](https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/using-model-armor-policies)

**Cloud SQL for MySQL**

The release note on [August 13, 2025](https://cloud.google.com/sql/docs/mysql/release-notes#August_13_2025) regarding Private Service Connect (PSC) outbound connectivity has been updated.

PSC outbound connectivity is required for [homogeneous migrations](https://cloud.google.com/database-migration/docs/homogeneous-migrations) to PSC-enabled Cloud SQL instances using [Database Migration Service](https://cloud.google.com/database-migration/docs). For more information, see [PSC outbound connections](https://cloud.google.com/sql/docs/mysql/about-private-service-connect#psc-outbound).

**Cloud SQL for PostgreSQL**

The release note on [August 13, 2025](https://cloud.google.com/sql/docs/postgres/release-notes#August_13_2025) regarding Private Service Connect (PSC) outbound connectivity has been updated.

PSC outbound connectivity is required for [homogeneous migrations](https://cloud.google.com/database-migration/docs/homogeneous-migrations) to PSC-enabled Cloud SQL instances using [Database Migration Service](https://cloud.google.com/database-migration/docs). For more information, see [PSC outbound connections](https://cloud.google.com/sql/docs/postgres/about-private-service-connect#psc-outbound).

**Compute Engine**

Hyperdisk Balanced High Availability (Hyperdisk Balanced HA) volumes attached to C3 instances have increased performance limits for several C3 machine types. The new limits for the updated machine types are as follows:

- `c3-*-8`: 50,000 IOPS and 800 MiB/s of throughput
- `c3-*-22`: 120,000 IOPS and 1,800 MiB/s of throughput
- `c3-*-44`: 160,000 IOPS and 2,400 MiB/s of throughput
- `c3-*-88`: 160,000 IOPS and 4,800 MiB/s of throughput
- `c3-*-176`: 160,000 IOPS and 10,000 MiB/s of throughput
- `c3-*-192`: 160,000 IOPS and 10,000 MiB/s of throughput

For more information, see [Performance limits when attached to an instance](https://docs.cloud.google.com/compute/docs/disks/hd-types/hyperdisk-balanced-ha#perf-limits).

**Generally available**: [Windows OS images](https://docs.cloud.google.com/compute/docs/images/os-details#network-features) have been updated with a new version of the gVNIC driver. Third generation and later compute instances that use these updated Windows OS images support up to [200 Gbps networking bandwidth](https://docs.cloud.google.com/compute/docs/network-bandwidth#summary-table) and [Jumbo frames](https://docs.cloud.google.com/compute/docs/network-bandwidth#jumbo-mtu).

**Dialogflow**

**Dialogflow CX (Conversational Agents)**: _This is a correction of the release note posted on [August 7, 2025](https://docs.cloud.google.com/dialogflow/docs/release-notes#August_07_2025)_. All deactivated models are now automatically upgraded to model `gemini- 2.5-flash` with the exception of **generative fallback**, which is automatically upgraded to `gemini-2.5-flash-lite`.

**Dialogflow CX (Conversational Agents)**: The following regions are now available:

- `asia-southeast2`
- `europe-west4`
- `europe-west6`

**Dialogflow CX (Conversational Agents)**: New prompt security controls are available in **agent settings**. See the [agent settings documentation](https://cloud.google.com/dialogflow/cx/docs/concept/agent-settings#settings-generative-prompt-security) for details.

**Dialogflow CX (Conversational Agents)** The [model](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions) `gemini-2.5-flash-lite` is now available in all regions, and `gemini-2.5-flash` is now GA. These changes apply to the following features:

- Generators
- Playbooks
- Data store tools

**Google Cloud Contact Center as a Service**

**Agent desktop is GA**

Agent desktop is now [generally available (GA)](https://cloud.google.com/products?e=48754805&hl=en#product-launch-stages). Agent desktop is a customizable interface that provides agents quick access to the information and tools they need to handle customer sessions. The desktop layout includes the agent adapter as well as configurable panels that display information or tools. You can configure a distinct desktop layout for each session type: inbound calls, outbound calls, or chats. You can then configure which desktop layout that an agent sees when they answer an inbound call, place an outbound call, or handle a chat. You can also configure announcements to communicate updates, alerts, and other important information directly to agents. For more information, see [Agent desktop](https://cloud.google.com/contact-center/ccai-platform/docs/agent-desktop-overview).

The agent desktop provides the following capabilities:

- **Create desktop layouts**. With agent desktop, you can create customized desktop layouts for different use cases for your human agents. These include receiving inbound calls, placing outbound calls, and handling chat sessions. Your layouts can contain call adapters, chat adapters, and a wide variety of panels for other capabilities such as live transcripts, knowledge assist, disposition codes, and session data feeds. You can also configure custom panels to use as widgets that you can drag into panels. For more information, see [Create desktop layouts](https://cloud.google.com/contact-center/ccai-platform/docs/agent-desktop-create-desktop-layouts).

- **Configure custom panels**. A custom panel displays one or more URLs for external resources. These can be documentation, tools, or other resources. A custom panel appears as a widget in the desktop layout builder. Then, when you create desktop layouts, you can drag widgets into panels. For more information, see [Configure custom panels](https://cloud.google.com/contact-center/ccai-platform/docs/agent-desktop-configure-widgets).

- **Use widgets**. Widgets are containers of specific functionality that you can drag into panels in the desktop layout builder. The desktop layout builder comes with a number of pre-defined widgets, such as **Session Data Feed**, **Disposition Codes and Notes**, **Knowledge Assist**, and **Live Transcript**.

- **Configure desktop layouts for agents**. You can configure which desktop layout that agents see when they answer an inbound call, place an outbound call, or handle a chat. You can configure this globally, at the queue level, and at the team level. Queue-level layout settings take priority over global settings. Team-level settings take priority over both queue-level settings and default settings. For more information, see [Configure desktop layouts for agents](https://cloud.google.com/contact-center/ccai-platform/docs/agent-desktop-set-desktop-layouts).

- **Configure announcements**. With announcements, you can communicate updates, alerts, and other important information directly to agents. Announcements appear in the agent desktop as notification banners that persist until the agent dismisses them. Announcements also appear in the agent's announcement list. For more information, see [Configure announcements](https://cloud.google.com/contact-center/ccai-platform/docs/agent-desktop-configure-announcements).


**Google Cloud Managed Service for Apache Kafka**

Integration with [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/supported-products#table_managed_kafka) is in [preview](https://cloud.google.com/products#product-launch-stages).

**Google Kubernetes Engine**

**Kubernetes 1.34 is now available in the Rapid channel**

Kubernetes 1.34 is now available in the Rapid channel. For more information about the content of Kubernetes 1.34, read the [Kubernetes 1.34 Release Notes](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#changelog-since-v1330).

**Other changes in 1.34**

- **containerd 2.1:** GKE nodes are now upgraded to containerd 2.1. This release includes performance improvements such as faster image downloads. For a complete list of changes, see the official [containerd 2.1 release notes](https://github.com/containerd/containerd/releases/tag/v2.1.0).
- **VPA InPlaceOrRecreate**: This version introduces a [new InPlaceOrRecreate mode in Vertical Pod Autoscaler (VPA)](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler/enhancements/4016-in-place-updates-support) (Public Preview) powered by In-Place Pod Resize (IPPR/IPPU) that allows automatically rightsizing workloads often without recreating the Pod. This mode ensures seamless service continuity while minimizing costs during idle periods. If you haven't used VPA with your workloads before, enable Vertical Pod Autoscaler on your cluster and then create a VPA Object for a workload.

**Deprecated in 1.34**

The [v1beta1](https://github.com/kubernetes/kubelet/tree/v0.34.0/pkg/apis/dra/v1beta1) gRPC API between the Kubelet and DRA drivers is deprecated in this release in favor of the [v1](https://github.com/kubernetes/kubelet/tree/v0.34.0/pkg/apis/dra/v1) API. This API will continue to function but we recommend that all drivers move to the v1 API to prepare for the eventual removal of the v1beta1 API.

**CNI spec version for GKE Dataplane V2 updated to v1.1.0**

Starting with GKE patch version 1.34, clusters using [GKE Dataplane V2](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dataplane-v2) are being updated from [CNI spec](https://www.cni.dev/docs/spec/) v0.3.1 to v1.1.0.

Action required: If you use your own CNI plugins in your GKE cluster (such as self-managed open-source Istio), you must upgrade them
to a version compatible with CNI spec v1.1.0 to prevent errors.

**New features in Kubernetes 1.34**

- The [Kubernetes Dynamic Resource Allocation (DRA) APIs](https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/#api) are now generally available. For more information about using DRA in GKE, see [About dynamic resource allocation in GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-dynamic-resource-allocation). The Prioritized list and Admin access features have been promoted to beta and will be enabled by default. The kubelet API has been updated to report status on resources allocated through DRA.
- [The Sleep Action for Pod prestop lifecycle hook](https://github.com/kubernetes/enhancements/issues/3960) is now GA. This can be used to delay Pod termination for graceful shutdown.
- [Streaming List Response Encoding](https://github.com/kubernetes/enhancements/issues/5116) is now GA. It enables efficient handling of requests for large object collections, improving API server reliability and performance.
- [In-Place Pod Resize](https://github.com/kubernetes/enhancements/issues/1287), which was in beta, is now improved by adding support for decreasing memory limits with best-effort OOM protection. Improved deferred resize retries are also added, which are now prioritized and more responsive to resources becoming available. A new `ResizeCompleted` event records when a resize is completed.

On clusters with GKE Dataplane V2 that are on GKE version 1.34 and later, the [ptp plugin](https://www.cni.dev/plugins/current/main/ptp) is removed from the Container Network Interface (CNI) path. Pods that are created on new nodes have interfaces named `lxc[INTERFACE_HASH]` instead of `gke[INTERFACE_HASH]`. Additionally, the CNI configuration is moving from the `netd` DaemonSet to the `cni-writer` container in the `anetd` DaemonSet. For more information, see [Overview of GKE Dataplane V2](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dataplane-v2#introduction).

GKE alpha clusters enable all alpha and the default beta feature gates, which help you to test and validate upcoming Kubernetes capabilities. You can now modify the feature gates to enable or disable differently from the default values, which provides more granular control when leveraging these experimental features. Note that alpha clusters shouldn't be used for production workloads to ensure that your workloads remain stable and performant. For more information, see [Alpha clusters](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/alpha-clusters).

**Google SecOps**

**Time zone override for forwarder logs**

Google SecOps now lets you override the default time zone for your logs when you create or configure a forwarder.

For details, see [Add collector configuration](https://docs.cloud.google.com/chronicle/docs/install/forwarder-management-configurations#add-collectors).

**Improved Okta and Symantec Endpoint Protection parsers**

These changes are currently in Preview.

The Okta and Symantec Endpoint Protection parsers are now more efficient, with increased log-field coverage and more-accurate log-field mappings. These changes include new UDM fields and updated field mappings. We advise you to opt-in and get these new versions.

- For details on the Okta parser, see [UDM mapping table](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/okta#udm_mapping_table) and [UDM mapping delta reference](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/okta#udm_mapping_delta_reference).

- For details on the Symantec Endpoint Protection parser, see [Collect Symantec Endpoint Protection logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-endpoint-protection#udm_mapping_table) and [UDM mapping delta reference](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-endpoint-protection#udm-mapping-delta).


**CBN alerts functionality removed from all prebuilt parsers**

As part of deprecating the Configuration Based Normalization (CBN) alerts functionality, all [prebuilt parsers](https://docs.cloud.google.com/chronicle/docs/event-processing/manage-parser-updates#types_of_parsers) that included the CBN alerts functionality were updated, and the functionality was removed.

**Google SecOps SIEM**

**CBN alerts functionality removed from all prebuilt parsers**

As part of deprecating the Configuration Based Normalization (CBN) alerts functionality, all [prebuilt parsers](https://docs.cloud.google.com/chronicle/docs/event-processing/manage-parser-updates#types_of_parsers) that included the CBN alerts functionality were updated, and the functionality was removed.

**Time zone override for forwarder logs**

Google SecOps now lets you override the default time zone for your logs when you create or configure a forwarder.

For details, see [Add collector configuration](https://docs.cloud.google.com/chronicle/docs/install/forwarder-management-configurations#add-collectors).

**Improved Okta and Symantec Endpoint Protection parsers**

These changes are currently in Preview.

The Okta and Symantec Endpoint Protection parsers are now more efficient, with increased log-field coverage and more-accurate log-field mappings. These changes include new UDM fields and updated field mappings. We advise you to opt-in and get these new versions.

- For details on the Okta parser, see [UDM mapping table](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/okta#udm_mapping_table) and [UDM mapping delta reference](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/okta#udm_mapping_delta_reference).

- For details on the Symantec Endpoint Protection parser, see [Collect Symantec Endpoint Protection logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-endpoint-protection#udm_mapping_table) and [UDM mapping delta reference](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-endpoint-protection#udm-mapping-delta).


**Time zone override for forwarder logs**

Google SecOps now lets you override the default time zone for your logs when you create or configure a forwarder.

For details, see [Add collector configuration](https://docs.cloud.google.com/chronicle/docs/install/forwarder-management-configurations#add-collectors).

**Improved Okta and Symantec Endpoint Protection parsers**

These changes are currently in Preview.

The Okta and Symantec Endpoint Protection parsers are now more efficient, with increased log-field coverage and more-accurate log-field mappings. These changes include new UDM fields and updated field mappings. We advise you to opt-in and get these new versions.

- For details on the Okta parser, see [UDM mapping table](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/okta#udm_mapping_table) and [UDM mapping delta reference](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/okta#udm_mapping_delta_reference).

- For details on the Symantec Endpoint Protection parser, see [Collect Symantec Endpoint Protection logs](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-endpoint-protection#udm_mapping_table) and [UDM mapping delta reference](https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/symantec-endpoint-protection#udm-mapping-delta).


**CBN alerts functionality removed from all prebuilt parsers**

As part of deprecating the Configuration Based Normalization (CBN) alerts functionality, all [prebuilt parsers](https://docs.cloud.google.com/chronicle/docs/event-processing/manage-parser-updates#types_of_parsers) that included the CBN alerts functionality were updated, and the functionality was removed.

**reCAPTCHA**

reCAPTCHA Mobile SDK v18.8.0-beta03 is available for Android. This version contains reliability improvements and bug fixes.

reCAPTCHA Mobile SDK 18.8.0-beta02 is now available for iOS. This version contains reliability improvements and bug fixes.

## September 03, 2025

**Anti Money Laundering AI**

New minor engine versions released for retail line of business within the v004 tuning version. This extends support for the major version and includes no significant changes compared to the previous minor version.

New minor engine version released for commercial line of business within the v004 tuning version. This extends support for the major version and includes no significant changes versus the previous minor version.

**Apigee APIM Operator**

On September 3, 2025, we released an updated version of Apigee.

**Apigee Server-Sent Events (SSE) and EventFlows are supported for use with the Apigee Extension Processor.**

The Apigee SSE feature enables continuous response streaming from server-sent event (SSE) endpoints to clients in real time. To learn more about this feature, see [Streaming server-sent events](https://docs.cloud.google.com/apigee/docs/api-platform/develop/server-sent-events).

The Apigee Extension Processor is a [traffic extension](https://docs.cloud.google.com/service-extensions/docs/overview#integration-lb) that lets you use Cloud Load Balancing to send callouts from the data processing path of the application load balancer to the Apigee Extension Processor. To learn more, see the [Apigee Extension Processor overview](https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-overview).

**Apigee X**

On September 3, 2025, we released an updated version of Apigee.

**Apigee Server-Sent Events (SSE) and EventFlows are supported for use with the Apigee Extension Processor.**

The Apigee SSE feature enables continuous response streaming from server-sent event (SSE) endpoints to clients in real time. To learn more about this feature, see [Streaming server-sent events](https://docs.cloud.google.com/apigee/docs/api-platform/develop/server-sent-events).

The Apigee Extension Processor is a [traffic extension](https://docs.cloud.google.com/service-extensions/docs/overview#integration-lb) that lets you use Cloud Load Balancing to send callouts from the data processing path of the application load balancer to the Apigee Extension Processor. To learn more, see the [Apigee Extension Processor overview](https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-overview).

**Backup and DR**

An issue where Backup and DR Service management charges for SAP HANA backup were calculated using the allocated size of the database disk volume, rather than the amount of data in the database. This issue only affected Backup and DR Service deployments where SAP HANA was backed up using either the Volume level (LVM CBT) or Persistent Disk snapshot backup methods.

**BigQuery**

BigQuery now supports [soft failover](https://docs.cloud.google.com/bigquery/docs/managed-disaster-recovery) with managed disaster recovery. This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

You can [flatten records](https://docs.cloud.google.com/bigquery/docs/data-prep-get-suggestions#flatten-records) in [BigQuery data preparation](https://docs.cloud.google.com/bigquery/docs/data-prep-introduction) with a single operation. This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

The `INFORMATION_SCHEMA.RESERVATIONS_TIMELINE` view now includes the [`per_second_details` schema field](https://docs.cloud.google.com/bigquery/docs/information-schema-reservation-timeline#schema). This new field provides information regarding reservation capacity and usage on a per-second basis, and also includes details on autoscale utilization. This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Carbon Footprint**

We recently released a new technical paper, ["Measuring the Environmental Impact of Delivering AI at Google Scale"](https://arxiv.org/abs/2508.15734) and [blogpost](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference). This research establishes a more comprehensive methodology for measuring the energy, emissions, and water consumption of AI inference in a live production environment. Our goal is to promote greater transparency and encourage the industry to align on more standardized, comprehensive measurement frameworks.

Currently, the data in Google Cloud Carbon Footprint for AI services does not fully reflect this comprehensive approach, which we believe is the most transparent environmental impact assessment from AI labs today. To better align with this new, more detailed methodology, we will be updating our carbon accounting pipeline for services that use AI, such as Vertex AI.

The new methodology provides a more accurate and complete picture of the environmental impact of AI services. We anticipate that this change, which will be implemented during our next semi-annual methodology refresh, may result in an increase in the emissions data for some of our Cloud AI services. However, we believe this move to more actionable data will enable us to more readily incentivize and track optimizations for these AI services.

The updated data will be released with the January 2026 methodology refresh, which is expected to be available in mid-February 2026. We believe this is an important step toward providing you with the most accurate and actionable data possible to manage your cloud usage more sustainably.

**Cloud Composer**

_(Cloud Composer 2)_ Cloud Composer's high availability infrastructure was
enhanced to provide greater resilience against zonal outages. This change rolls
out gradually over several releases to all regions supported by
Cloud Composer 2.

_(Available without upgrading)_ Cloud Composer 3 now supports DNS resolution
for
[regional service endpoints](https://cloud.google.com/vpc/docs/regional-service-endpoints).
You can now reach regional service endpoints from
DAGs in your environment. This change is available in Public IP environments
without additional configuration. For Private IP environments, an environment
must be
[connected to a VPC network](https://cloud.google.com/composer/docs/composer-3/connect-vpc-network)
where private endpoints are configured.

You can now check if a Cloud Composer 2 environment's configuration
[is compatible with Cloud Composer 3](https://cloud.google.com/composer/docs/composer-2/upgrade-environments#major-version-upgrade).
We recommend doing this check before migrating to Cloud Composer 3.

New [Airflow builds](https://cloud.google.com/composer/docs/composer-versions#images-composer-3)
are available in Cloud Composer 3:

- [composer-3-airflow-2.10.5-build.13](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-10-5-build-13) (default)
- [composer-3-airflow-2.9.3-build.33](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-9-3-build-33)

New [images](https://cloud.google.com/composer/docs/composer-versions#images-composer-2)
are available in Cloud Composer 2:

- [composer-2.14.1-airflow-2.10.5](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-1-airflow-2-10-5) (default)
- [composer-2.14.1-airflow-2.9.3](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-1-airflow-2-9-3)

The following Cloud Composer versions and builds have reached their
[end of support period](https://cloud.google.com/composer/docs/composer-versioning-overview#version-deprecation-and-support):
composer-2.9.2-\*, composer-2.9.3-\*, and composer-3-airflow-2.7.3-build.15.

**Cloud Run**

You can [configure GPU](https://cloud.google.com/run/docs/configuring/workerpools/gpu) in your Cloud Run worker pool (Preview).

**Cloud SQL for MySQL**

Cloud SQL Managed Connection Pooling is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)). Managed Connection Pooling lets you scale your workloads by optimizing resource utilization for Cloud SQL instances using pooling.

For more information, see [Managed Connection Pooling overview](https://cloud.google.com/sql/docs/mysql/managed-connection-pooling).

You can now enable your instance to take a final backup at instance deletion and define its retention period by setting the final backup [instance setting](https://cloud.google.com/sql/docs/mysql/instance-settings).

You can also create a [custom organization policy](https://cloud.google.com/sql/docs/mysql/org-policy/custom-org-policy) to define final backup instance settings.
For more information, see [Final backup](https://cloud.google.com/sql/docs/mysql/backup-recovery/backups#final-backup).

**Cloud SQL for PostgreSQL**

You can now enable your instance to take a final backup at instance deletion and define its retention period by setting the final backup [instance setting](https://cloud.google.com/sql/docs/postgres/instance-settings).

You can also create a [custom organization policy](https://cloud.google.com/sql/docs/postgres/org-policy/custom-org-policy) to define final backup instance settings.
For more information, see [Final backup](https://cloud.google.com/sql/docs/postgres/backup-recovery/backups#final-backup).

**Cloud SQL for SQL Server**

You can now enable your instance to take a final backup at instance deletion and define its retention period by setting the final backup [instance setting](https://cloud.google.com/sql/docs/sqlserver/instance-settings).

You can also create a [custom organization policy](https://cloud.google.com/sql/docs/sqlserver/org-policy/custom-org-policy) to define final backup instance settings.
For more information, see [Final backup](https://cloud.google.com/sql/docs/sqlserver/backup-recovery/backups#final-backup).

**Compute Engine**

Starting with version `20250901.00`, the guest agent is migrated to a new
plugin-based architecture to improve modularity. You can revert to the previous
version by setting the metadata attribute `enable-guest-agent-core-plugin` to
`FALSE`. For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

This plugin-based guest agent is available for the following operating systems:

- Red Hat Enterprise Linux (RHEL) 9
- Rocky Linux 9
- CentOS Stream 9
- Oracle Linux 9
- AlmaLinux 9

With the introduction of the plugin-based architecture, the guest agent includes
the following updates:

- A new command-line tool, `ggactl_plugin`, is available to manage and restart
the guest agent core plugin. To restart the agent, run:


```
ggactl_plugincorepluginrestart

```


For more information, see [Restarting the guest agent](https://cloud.google.com/compute/docs/images/manage-guest-agent#restart-guest-agent).

- All guest agent components now use a new logging framework. This framework
lets you set the logging level in the
[guest agent configuration file](https://cloud.google.com/compute/docs/images/manage-guest-agent#update-guest-agent-config).
For more information about the logging options, see [core settings](https://cloud.google.com/compute/docs/images/manage-guest-agent#core)
in the configuration options table.

- The workload refresh service `gce-workload-cert-refresher` is now part of the
guest agent's core plugin. It is no longer a separate systemd service.

- The guest agent updates the metadata script runner and the Authorized Keys
binary (Windows only) to use the new, configurable logging framework.
Compatibility managers are included to facilitate the migration.


An issue is fixed where network routes were not consistently applied
( [GitHub Issue #516](https://github.com/GoogleCloudPlatform/guest-agent/issues/516)).
The system now consistently applies network routes by monitoring the route table
and re-adding routes when they disappear.

**Config Connector**

Config Connector version 1.134.0 is now available.

Improved reconciliation by migrating the following resources from the Terraform-based or DCL-based controller to the new direct controller. These resources are migrated automatically and you no longer need to apply the `opt-in` annotation to enable the direct controller:

- [`CloudIdentityGroup`](https://cloud.google.com/config-connector/docs/reference/resource-docs/cloudidentity/cloudidentitygroup)

- [`CloudIdentityMembership`](https://cloud.google.com/config-connector/docs/reference/resource-docs/cloudidentity/cloudidentitymembership)


New Fields:

- `ContainerCluster`: DNS endpoint is supported in ContainerCluster.

Bug Fixes:

- `ConfigConnectorContext`:
 - [PR#4995](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/4995): `status.observedGeneration` is now being set on the ConfigConnectorContext.
 - [PR#4657](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/4657): Added `spec.managerNamespace`.
- `SQLInstance`:
 - [PR#4838](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/4838): Fixed bug in SQLInstance `maintenanceVersion` UPDATE operation
 - [PR#4843](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/4843): Set status on acquisition for SQLInstance controller
 - [PR#4857](https://github.com/GoogleCloudPlatform/k8s-config-connector/pull/4857): Support SQLInstance `maintenanceVersion` in CREATE operation

**Dataplex**

[Natural language search](https://docs.cloud.google.com/dataplex/docs/search-assets) in Dataplex Universal Catalog is available in [preview](https://cloud.google.com/products#product-launch-stages).

Natural language search extends keyword search to support natural language queries. It lets you find resources using everyday language, eliminating the need for complex syntax.

**Document AI**

Custom extractor model `pretrained-foundation-model-v1.5-pro-2025-06-20` is
available as General Availability ( [GA](https://cloud.google.com/products/#product-launch-stages)).

For more information about available models, see the [custom\
extractor](https://docs.cloud.google.com/document-ai/docs/ce-with-genai) page.

**Gemini on GDC API on GDC connected**

This is the Public Preview release of Gemini on Google Distributed Cloud connected API.

This release of Gemini on GDC connected API contains the following known issues:

- **Servo metrics not captured by Cloud Monitoring.** Servo metrics for Gemini on GDC connected API are not captured by Cloud Monitoring. Other supported metrics are captured as expected.

- **User identity is not supported.** To successfully deploy a Gemini on GDC connected API endpoint, you must use a service account to generate the access credentials.

- **Service account keys expire after 14 days.** If you use a service account key older than 14 days, you can't use it to generate endpoint access credentials. In such situations, you must generate a fresh service account key.

- **Disabling Cloud projects or Cloud services is not supported.** To disable a Cloud project or a Cloud service on your Gemini on GDC connected API deployment, contact your Google representative.

- **Model deployment might intermittently fail**. If you encounter a model deployment failure, contact your Google representative to resolve this issue.


**Generative AI on Vertex AI**

**Vertex AI RAG Engine: Managed Database (Spanner)**

Customers will be charged for the use of a Google-managed Spanner instance that's provisioned in a Google tenant project, using standard Spanner SKUs.

For more information, see [Vertex AI RAG Engine billing](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-engine-billing).

**Google Kubernetes Engine**

#### (2025-R37) Version updates

- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2527000
 - 1.28.15-gke.2599000
 - 1.29.15-gke.1713000
 - 1.29.15-gke.1820000
 - 1.30.14-gke.1011000
 - 1.31.11-gke.1101000
 - 1.32.7-gke.1016000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2547000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2547000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1756000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.

In GKE version 1.33.3-gke.1392000 or later, you can use ComputeClasses to provision Confidential GKE Nodes with any supported Confidential Computing type. This feature is now generally available. For more information, see [Confidential GKE Nodes](https://cloud.google.com/kubernetes-engine/docs/how-to/confidential-gke-nodes).

#### (2025-R37) Version updates

- The following versions are now available:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.31.11-gke.1101000
 - 1.32.6-gke.1125000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.

#### (2025-R37) Version updates

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - [1.34.0-gke.1477000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
 - [1.34.0-gke.1497000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1036000
 - 1.31.11-gke.1101000
 - 1.32.7-gke.1079000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.34 to version [1.34.0-gke.1477000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) with this release.

#### (2025-R37) Version updates

- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1011000
 - 1.31.11-gke.1101000
 - 1.32.7-gke.1016000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.

#### (2025-R37) Version updates

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
 - [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.

#### (2025-R37) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- Version [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
 - [1.34.0-gke.1477000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
 - [1.34.0-gke.1497000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1036000
 - 1.31.11-gke.1101000
 - 1.32.7-gke.1079000
 - 1.33.3-gke.1136000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.34 to version [1.34.0-gke.1477000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.34.md#v1340) with this release.

### Regular channel

- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Regular channel:
 - 1.30.14-gke.1011000
 - 1.31.11-gke.1101000
 - 1.32.7-gke.1016000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.

### Stable channel

- The following versions are now available in the Stable channel:
 - [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
 - [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.

### Extended channel

- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2527000
 - 1.28.15-gke.2599000
 - 1.29.15-gke.1713000
 - 1.29.15-gke.1820000
 - 1.30.14-gke.1011000
 - 1.31.11-gke.1101000
 - 1.32.7-gke.1016000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2547000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2547000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1756000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.

### No channel

- The following versions are now available:
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2610000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1835000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1130000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1083000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1172000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.31.11-gke.1101000
 - 1.32.6-gke.1125000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.

**Google SecOps**

**Extended match window for multi-event rules**

You can now configure rules to analyze data over a longer period. The maximum match window for these rules has been extended to 14 days. The run frequency for multi-event rules is automatically set based on the rule's match window:

- For a window size of 1 to 48 hours, the run frequency is 1 hour.

- For a window size greater than 48 hours, the run frequency is 24 hours.


**Google SecOps Marketplace**

**Google Threat Intelligence**: Version 3.0

- Extended supported filters in the following connector:

 - **Google Threat Intelligence - ASM Issues Connector**

**Google SecOps SIEM**

**Extended match window for multi-event rules**

You can now configure rules to analyze data over a longer period. The maximum match window for these rules has been extended to 14 days. The run frequency for multi-event rules is automatically set based on the rule's match window:

- For a window size of 1 to 48 hours, the run frequency is 1 hour.

- For a window size greater than 48 hours, the run frequency is 24 hours.


**Extended match window for multi-event rules**

You can now configure rules to analyze data over a longer period. The maximum match window for these rules has been extended to 14 days. The run frequency for multi-event rules is automatically set based on the rule's match window:

- For a window size of 1 to 48 hours, the run frequency is 1 hour.

- For a window size greater than 48 hours, the run frequency is 24 hours.


**Google Threat Intelligence**: Version 3.0

- Extended supported filters in the following connector:

 - **Google Threat Intelligence - ASM Issues Connector**

**Google SecOps SOAR**

**Google Threat Intelligence**: Version 3.0

- Extended supported filters in the following connector:

 - **Google Threat Intelligence - ASM Issues Connector**

**Guest Environment**

Starting with version `20250901.00`, the guest agent is migrated to a new
plugin-based architecture to improve modularity. You can revert to the previous
version by setting the metadata attribute `enable-guest-agent-core-plugin` to
`FALSE`. For more information about the plugin-based architecture, see
[Guest agent](https://cloud.google.com/compute/docs/images/guest-agent).

This plugin-based guest agent is available for the following operating systems:

- Red Hat Enterprise Linux (RHEL) 9
- Rocky Linux 9
- CentOS Stream 9
- Oracle Linux 9
- AlmaLinux 9

With the introduction of the plugin-based architecture, the guest agent includes
the following updates:

- A new command-line tool, `ggactl_plugin`, is available to manage and restart
the guest agent core plugin. To restart the agent, run:


```
ggactl_plugincorepluginrestart

```


For more information, see [Restarting the guest agent](https://cloud.google.com/compute/docs/images/manage-guest-agent#restart-guest-agent).

- All guest agent components now use a new logging framework. This framework
lets you set the logging level in the
[guest agent configuration file](https://cloud.google.com/compute/docs/images/manage-guest-agent#update-guest-agent-config).
For more information about the logging options, see [core settings](https://cloud.google.com/compute/docs/images/manage-guest-agent#core)
in the configuration options table.

- The workload refresh service `gce-workload-cert-refresher` is now part of the
guest agent's core plugin. It is no longer a separate systemd service.

- The guest agent updates the metadata script runner and the Authorized Keys
binary (Windows only) to use the new, configurable logging framework.
Compatibility managers are included to facilitate the migration.


An issue is fixed where network routes were not consistently applied
( [GitHub Issue #516](https://github.com/GoogleCloudPlatform/guest-agent/issues/516)).
The system now consistently applies network routes by monitoring the route table
and re-adding routes when they disappear.

**Retail API**

**Vertex AI Search for commerce: Conversational Commerce agent, GA**

The Conversational Commerce agent uses LLM and conversational product filtering to provide users with a real-time, ongoing conversational experience. The conversational product filtering feature functions as part of the Guided Search package, helping narrow down search queries sooner by presenting users with either relevant products, follow-up questions, or both.

The Conversational Commerce agent is generally available (GA). For information, see [Conversational Commerce agent](https://cloud.google.com/retail/docs/conversational-search) and [Conversational product filtering](https://cloud.google.com/retail/docs/conversational-filtering).

**Spanner**

You can import your own data into a Spanner database by using a CSV file, a MySQL dump file, or a PostgreSQL dump file.

Additionally, you can populate new databases in an existing Spanner instance from sample datasets that
help you explore Spanner capabilities such as its relational model, full-text search, vector search, or Spanner Graph.

For more information, see [Create and manage databases](https://cloud.google.com/spanner/docs/create-manage-databases).

**VPC Service Controls**

[Preview stage](https://cloud.google.com/products#product-launch-stages) support for the following integration:

- [Google Cloud Managed Service for Apache Kafka](https://cloud.google.com/vpc-service-controls/docs/supported-products#table_managed_kafka)

## September 02, 2025

**Access Approval**

Access Approval supports Web Risk in the GA stage.

**Access Transparency**

Access Transparency supports Web Risk in the GA stage.

**AlloyDB for PostgreSQL**

You can create [organization policies with custom constraints](https://cloud.google.com/alloydb/docs/org-policy) for AlloyDB backups and clusters, and a custom constraint with any field for an AlloyDB instance. This feature is generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Anthos Config Management**

Config Sync is now available as part of the standard GKE offering and no longer requires GKE Enterprise. For more details on the removal of GKE Enterprise, see the [GKE release notes](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes#September_02_2025).

**BigQuery**

You can now create a [remote model based on an open embedding model from Vertex Model Garden or Hugging Face that is deployed to Vertex AI](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open). Options include E5 Embedding and other leading open embedding generation models. You can then use the [`ML.GENERATE_EMBEDDING` function](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-embedding) with this remote model to generate embeddings.

Try this feature with the [Generate text embeddings by using an open model and the `ML.GENERATE_EMBEDDING` function](https://docs.cloud.google.com/bigquery/docs/generate-text-embedding-tutorial-open-models) tutorial.

This feature is in [Preview](https://cloud.google.com/products/#product-launch-stages).

You can now create a [remote model](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) based on the Vertex AI `gemini-embedding-001` model. You can then use the [`ML.GENERATE_EMBEDDING` function](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-embedding) with this remote model to generate embeddings. This feature is in [Preview](https://cloud.google.com/products/#product-launch-stages).

You can now reference BigQuery ML and DataFrames in your [prompts](https://docs.cloud.google.com/bigquery/docs/colab-data-science-agent#sample-prompts) when you use the [Data Science Agent](https://docs.cloud.google.com/bigquery/docs/colab-data-science-agent) in a BigQuery notebook. The Data Science Agent is in [Preview](https://cloud.google.com/products/#product-launch-stages).

You can now configure listings for multiple regions for shared datasets and linked dataset replicas in BigQuery sharing. For more information, see [Create a listing](https://docs.cloud.google.com/bigquery/docs/analytics-hub-manage-listings#create_a_listing). This feature is in [preview](https://cloud.google.com/products#product-launch-stages).

You can now enable the automatic selection of a processing location in your pipeline configurations. For more information, see [Create pipelines](https://docs.cloud.google.com/bigquery/docs/create-pipelines). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Cloud Build**

Dark theme is now available for Cloud Build. To enable the dark theme, in the Google Cloud console, click **Settings and utilities** \> **Preferences**. In the navigation menu, click **Appearance**, and then select your color theme and click **Save**.

**Cloud Deploy**

You can now use custom constraints with Organization Policy to provide more granular control over specific fields for some Cloud Deploy resources. For more information, see [Use custom organization policies](https://cloud.google.com/deploy/docs/custom-org-policy).

**Cloud Service Mesh**

**1.26.4-asm.1 is now available for in-cluster Cloud Service Mesh.**

This patch release contains a fix for a [use-after-free (UAF) vulnerability in the DNS cache](https://www.cve.org/CVERecord?id=CVE-2025-54588). For more information, see the [security bulletin](https://cloud.google.com/service-mesh/docs/security-bulletins#gcp-2025-048).

Only clusters running in-cluster Cloud Service Mesh version 1.26 are affected. If you are running an earlier in-cluster version or managed Cloud Service Mesh, you are not affected and do not need to take any action.

For details on upgrading Cloud Service Mesh, refer to [Upgrade Cloud Service Mesh](https://cloud.google.com/service-mesh/docs/upgrade/upgrade).

**Confidential Space**

A new Confidential Space image (250800) is available.

**Config Controller**

Config Controller is now available as part of the standard GKE offering and no longer requires GKE Enterprise. For more details on the removal of GKE Enterprise, see the [GKE release notes](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes#September_02_2025).

**Container Optimized OS**

### cos-beta-125-19216-0-33

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.41](https://cos.googlesource.com/third_party/kernel/+/63514cac0bb36911759fd907b87c654e5fed76d7) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.33/lakitu/gpu_driver_versions.textproto) |

Added iRDMA support in the Linux kernel.

Enabled dynamic vlan configuration for non-primary NICs.

Added support for the Lustre 2.14.0\_p216 drivers.

Upgraded sys-apps/file to v5.46-r3.

Upgraded sys-apps/hwdata to v0.398.

Fixed CVE-2025-6052 in dev-libs/glib.

Fixed KCTF-aba0c94 in the Linux kernel.

Fixed KCTF-62708b9 in the Linux kernel.

Fixed KCTF-6db015f in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811541 -> 811504

### cos-117-18613-339-52

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/8336c891d963e19a50f4bd8fc085852b3153ec4d) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.52/lakitu/gpu_driver_versions.textproto) |

Upgraded sys-apps/hwdata to v0.398.

Upgraded sys-apps/file to v5.46-r3.

Fixed CVE-2025-6052 in dev-libs/glib.

Fixed KCTF-aba0c94 in the Linux kernel.

Fixed KCTF-62708b9 in the Linux kernel.

Fixed KCTF-6db015f in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811728 -> 811812

### cos-121-18867-199-52

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/e6bcea4bc13acfe8bb9c88cc70784179495c68da) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.52/lakitu/gpu_driver_versions.textproto) |

Upgraded sys-apps/hwdata to v0.398.

Fixed CVE-2025-6052 in dev-libs/glib.

Fixed KCTF-aba0c94 in the Linux kernel.

Fixed KCTF-62708b9 in the Linux kernel.

Fixed KCTF-6db015f in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811817 -> 811774

### cos-113-18244-448-36

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.144](https://cos.googlesource.com/third_party/kernel/+/f3d65b53d35602dba107732c8ff74246ec37c54c) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.36/lakitu/gpu_driver_versions.textproto) |

Upgraded sys-apps/file to v5.46-r3.

Upgraded sys-apps/hwdata to v0.398.

Fixed KCTF-62708b9 in the Linux kernel.

Fixed KCTF-aba0c94 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812035 -> 812049

### cos-109-17800-570-40

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.143](https://cos.googlesource.com/third_party/kernel/+/7ee6ea59a506ec4129b6bd62e046f8d180705344) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/17800.570.40/lakitu/gpu_driver_versions.textproto) |

Fixed KCTF-62708b9 in the Linux kernel.

Fixed KCTF-aba0c94 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812214 -> 812262

**Database Center**

You can create alerting policies for new database resources and signals, using
filters to restrict the monitored metric data. This feature lets you get
detailed insights into the health of your database fleet and troubleshoot
issues. You can filter data based on metric labels, such as signal type, or by
resource labels, such as the resource's location or name. For more information,
see
[Metrics and alerting policy filters](https://cloud.google.com/database-center/docs/metrics).

The following performance recommendations and insights are available in
Database Center:

- Replication lag for Bigtable.
- Outdated client for Bigtable.
- Connections burdening disk for Cloud SQL for SQL Server.
- Location org policy not satisfied for Spanner.

For more information, see
[Supported health issues](https://cloud.google.com/database-center/docs/database-health-issues#health-issue-categories).

**Dataform**

Dataform now automatically selects a processing location based on the datasets referenced in your SQL queries. This makes setting the default location optional in your workflow configurations. For more information, see [About repository settings](https://docs.cloud.google.com/dataform/docs/manage-repository#repository-settings). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

**Dataproc**

[Multi-tenant clusters](https://cloud.google.com/dataproc/docs/concepts/iam/sa-multi-tenancy) are now available in Preview. Many data engineers and scientists can share a multi-tenant cluster to execute their workloads in isolation from each other.

**Firestore**

Use [Query insights](https://docs.cloud.google.com/firestore/native/docs/query-insights) to view query performance metrics for your database. This feature is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Firestore in Datastore mode**

Use [Query insights](https://cloud.google.com/datastore/docs/query-insights) to view query performance metrics for your database. This feature is now generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Google Cloud Contact Center as a Service**

**Mobile SDK 2.14 is released**

Mobile SDK 2.14 includes the following updates:

- Android SDK and iOS SDK:

 - Support for virtual agent to virtual agent chat transfers by queue.

 - Support for hiding the download transcript button in the options menu, the post-chat screen, or both. For the Android SDK, see [SDK configuration](https://cloud.google.com/contact-center/ccai-platform/docs/android-sdk-guide#sdk-configuration). For the iOS SDK, see [Show or hide the download transcript button](https://cloud.google.com/contact-center/ccai-platform/docs/ios-sdk-guide#show-or-hide-download-transcript-button).

 - Improved accessibility, including better navigation and screen reader support.
- Android SDK:

 - Support for hiding the SDK using the `Ujet.hideSDK()` method. For more information, see [Hide the SDK](https://cloud.google.com/contact-center/ccai-platform/docs/android-sdk-guide#hide-sdk).

 - New event types: `MessageLinkClicked` and `QuickReplyClicked`. For more information, see [Event Notifications](https://cloud.google.com/contact-center/ccai-platform/docs/android-sdk-guide#UUID-b0019caa-2311-8ca3-64d7-f181ea921d77).

To support the new virtual agent chat transfer capabilities of this release, we've added a new configuration setting in the Google Cloud CCaaS portal. You can use this setting to hide transfer system messages in chat sessions with virtual agent to virtual agent transfers.

**Administrators**: In the **Settings > Chat > Web & Mobile Chat Settings** pane, there's a new **Transfers** checkbox.

For more information, see [Hide transfer messages in chat sessions](https://cloud.google.com/contact-center/ccai-platform/docs/va-to-va-transfers#hide-transfer-messages-in-chat-sessions).

**Google Cloud Managed Service for Apache Kafka**

Managed Service for Apache Kafka now supports [HIPAA Compliance on Google Cloud](https://docs.cloud.google.com/security/compliance/hipaa).

**Google Distributed Cloud (software only) for VMware**

Google Distributed Cloud (software only) for VMware 1.33.0-gke.799 is now available for [download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/downloads). To upgrade, see [Upgrade a cluster](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/upgrading). Distributed Cloud 1.33.0-gke.799 runs on Kubernetes v1.33.2-gke.700.

If you are using a third-party storage vendor, check the [GDC Ready storage partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document to make sure the storage vendor has already passed the qualification for this release.

After a release, it takes approximately 7 to 14 days for the version to become available for use with [GKE On-Prem API clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/cluster-lifecycle-management-tools): the Google Cloud console, the gcloud CLI, and Terraform.

- GA: Changed the cluster creation process so that all new clusters are [advanced clusters](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/concepts/advanced-clusters). Additionally, all cluster upgrades to 1.33 are automatically converted to advanced clusters.
- Upgraded the `etcd` component to version 3.4.33.

- GA: Enabled the `vsphere-metrics-exporter` component for advanced clusters. This exporter provides greater visibility into the VMware vSphere environment by collecting key performance and health metrics.
- GA: Added support for VM-Host affinity groups in advanced clusters. This feature allows for the creation of rules that constrain cluster nodes to run on specific, predefined groups of hosts.
- GA: Added support for automatic node resizing in advanced clusters. This feature optimizes resource use by automatically adjusting the CPU and memory allocated to control plane nodes in response to workload demands.
- Public Preview: Added support for Virtual Machine (VM) tracking using vSphere
tags in advanced clusters. This feature simplifies resource management by
automatically applying identifying tags to cluster VMs.
- GA: Introduced an Envoy proxy sidecar to the GKE Identity Service for clusters
that use Controlplane V2. This change enhances the security, reliability, and
performance of the authentication service.

The following issues were fixed in 1.33.0-gke.799:

- Fixed vulnerabilities listed in [Vulnerability fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/vulnerabilities).

**Google Distributed Cloud (software only) for bare metal**

Google Distributed Cloud for bare metal 1.33.0-gke.799 is now available for
[download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/downloads). To
upgrade, see [Upgrade\
clusters](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade).
Google Distributed Cloud for bare metal 1.33.0-gke.799 runs on Kubernetes
v1.33.2-gke.700.

After a release, it takes approximately 7 to 14 days for the version to become
available for installations or upgrades with the [GKE On-Prem API\
clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/installing/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

If you use a third-party storage vendor, check the [Ready storage\
partners](https://docs.cloud.google.com/anthos/docs/resources/partner-storage) document to make sure the
storage vendor has already passed the qualification for this release of Google
Distributed Cloud for bare metal.

The following features were added in 1.33.0-gke.799:

- **GA**: Introduced an Envoy sidecar into the GKE Identity Service to
increase security, reliability, and performance.

- **GA**: Added support for the Ubuntu 24.04 LTS operating system with Linux
kernel versions, such as 6.8 and 6.11. Support for Linux kernel 6.14 is
explicitly excluded.

- **GA**: Added the ability to override the cluster-level pod density setting
for individual node pools.

- **Preview**: Added Node Agent to give you the ability to transition from
using Ansible over SSH for cluster operations to a more secure, agent-based
model. Added [`bmctl\
nodeagent`](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/reference/bmctl#nodeagent)
commands to provide a straightforward and reliable process of migrating
existing clusters to use Node Agent.

- **Preview**: Added a bundled version of the [NVIDIA GPU Operator](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html#about-the-nvidia-gpu-operator)
(version 25.3.1). The bundled operator is an open-source solution for
managing the NVIDIA software components needed to provision and manage GPU
devices.

- **Preview**: Added Dynamic Resource Allocation, a Kubernetes API that lets
you request and share generic resources, such as GPUs, among pods and
containers. When enabled, this capability helps you run AI workloads by
dynamically and precisely allocating the GPU resources within your bare
metal clusters, improving resource utilization and performance for demanding
workloads.

- **Preview**: Added vertical Pod autoscaling, which lets you analyze and set
CPU and memory resources required by Pods. Instead of having to set
up-to-date CPU requests and limits and memory requests and limits for the
containers in your Pods, you can configure vertical Pod autoscaling to
provide recommended values for CPU and memory requests and limits that you
can use to manually update your Pods, or you can configure vertical Pod
autoscaling to automatically update the values.

- **Preview**: Added support for skip minor version cluster upgrades. You can
directly upgrade your cluster control plane nodes (and entire cluster if
worker node pools aren't pinned at a lower version) to two minor versions
above the current version. Added the [`bmctl upgrade\
intermediate-version`](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/reference/bmctl#upgrade_intermediate-version)
to print the intermediate version for a skip minor version upgrade.

- Surface failures from node pool status to the `RecentFailures` field in
cluster status.

- Surface failures from failed preflight checks triggered by the cluster
controller to the `RecentFailures` field in cluster status.


The following functional changes were made in 1.33.0-gke.799:

- Changed logging behavior so that kubeadm logs show up in the journald of the
node machine where kubeadm runs.

- To help prevent stale ARP cache issues, `iptables-persistent` is installed
in Debian nodes.

- Cluster manifests are deployed using a Kubernetes job, allowing the cluster
operator to be more responsive to cluster events.

- Updated the validation checks for cluster upgrades to enforce the [cluster\
version skew\
rules](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade-lifecycle#version_skew)
for user clusters. If the upgrade version information for a user cluster
doesn't comply with the version skew rules, the upgrade is halted.

- Updated health checks and upgrade preflight checks to inspect for kubeadm
certificate expiration.

- Updated etcd version to 3.5.21.

- Removed support for Red Hat Enterprise Linux 8.8 as it is beyond the [Red\
Hat support\
window](https://access.redhat.com/support/policy/updates/errata#RHEL8_and_9_Life_Cycle).

- Removed support for Ubuntu 20.04 LTS as it has reached the end of [standard\
security maintenance in May\
2025](https://ubuntu.com/about/release-cycle#ubuntu-kernel-release-cycle).

- Upgraded `ansible-core` to 2.16.4 to support Python 3.12.

- Increased the RSA key size for Cluster API certifications to 4096 bits for
improved security.


The following issues were fixed in 1.33.0-gke.799:

- Fixed an issue where restoring a cluster that has a node with a GPU causes
instability of pods on the nodes.

- Fixed an issue that caused the Ansible playbook for handling Cloud Audit
Logging to fail and not complete.

- Fixed an issue that caused nodes to get stuck in maintenance mode. Health
checks have been updated so that the network check job skips connectivity
checks for nodes that are in maintenance mode.

- Fixed an issue where the CronJob for periodic health checks wasn't updating
after configuration changes.

- Fixed vulnerabilities listed in [Vulnerability\
fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities).


For information about the latest known issues, see [Google Distributed Cloud for bare metal known issues](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/troubleshooting/known-issues) in the Troubleshooting section.

**Google Kubernetes Engine**

Features that were part of GKE Enterprise are now available as part of the standard GKE offering, or offered as standalone SKUs.

The following advanced multi-cluster management and networking features are included in the GKE offering at no additional cost:

- Fleet dashboard
- Multi-team Management
- Config Sync
- Config Controller
- Managed Policy Controller
- Connect Gateway
- Network Function Optimizer
- Fully Qualified Domain Name (FQDN) Network Policy
- Inter-node Transparent Encryption

The following GKE Enterprise features continue to be available using their current standalone SKUs. If you are using any of these features, your billing is automatically transitioned to the corresponding standalone SKU.

- Managed Cloud Service Mesh
- Multicluster Gateways; Multicluster Ingress
- Binary Authorization
- Advanced Vulnerability Scanning
- GKE Extended Support (LTS)

**Policy Controller**

Policy Controller is now available as part of the standard GKE offering and no longer requires GKE Enterprise. For more details on the removal of GKE Enterprise, see the [GKE release notes](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes#September_02_2025).

**SAP on Google Cloud**

**Support for version 2 of Google Cloud's Agent for SAP has ended**

Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025.

If you're using version 2 of the agent, then we strongly recommend that you update to using a supported version as soon as possible. For information about how to update the agent, see [Update Google Cloud's Agent for SAP](https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-update).

**Security Command Center**

Vulnerability assessment for Google Cloud supports scanning disks configured
with customer-managed encryption keys (CMEK) for projects that are outside of
VPC Service Controls perimeters. For more information about how to scan disks
configured with CMEK, see
[Run Vulnerability Scans for CMEK disks](https://docs.cloud.google.com/security-command-center/docs/vulnerability-assessment-google-cloud#run-cmek-vulns).

**Sensitive Data Protection**

When configuring schedules for Cloud Storage data discovery, you can select data based on specific tags. For more information, see [Profile Cloud Storage data in an organization or folder](https://docs.cloud.google.com/sensitive-data-protection/docs/profile-org-folder-cloud-storage) or [Profile Cloud Storage data in a single project](https://docs.cloud.google.com/sensitive-data-protection/docs/profile-project-cloud-storage).

## September 01, 2025

**Apigee API hub**

**New API versions view**

API version information is now available as a separate tab in the **API details** page. You can view your API version details, copy API ID, create new API versions and more using the API versions tab.

For more information, see [Manage versions](https://docs.cloud.google.com/apigee/docs/apihub/manage-versions).

**BigQuery**

### Go

#### [1.70.0](https://github.com/googleapis/google-cloud-go/compare/bigquery/v1.69.0...bigquery/v1.70.0) (2025-08-28)

##### Features

- **bigquery/reservation:** Add Reservation.max\_slots field to Reservation proto, indicating the total max number of slots this reservation can use up to ( [f1de706](https://github.com/googleapis/google-cloud-go/commit/f1de7062db662aa6dfbf1e8cd2f0ac5df678e76d))
- **bigquery/reservation:** Add Reservation.scaling\_mode field and its corresponding enum message ScalingMode. This field should be used together with Reservation.max\_slots ( [f1de706](https://github.com/googleapis/google-cloud-go/commit/f1de7062db662aa6dfbf1e8cd2f0ac5df678e76d))
- **bigquery/storage/managedwriter:** Allow overriding proto conversion mapping ( [#12579](https://github.com/googleapis/google-cloud-go/issues/12579)) ( [ce9d29b](https://github.com/googleapis/google-cloud-go/commit/ce9d29bf2ca22877c64c9eea5b5c6489de141cc5)), refs [#12578](https://github.com/googleapis/google-cloud-go/issues/12578)
- **bigquery:** Add load/extract job completion ratio ( [#12471](https://github.com/googleapis/google-cloud-go/issues/12471)) ( [3dab483](https://github.com/googleapis/google-cloud-go/commit/3dab483ad579c65ce520d6d9a2f8ad738ad68c9c))
- **bigquery:** Load job and external table opts for custom time format, null markers and source column match ( [#12470](https://github.com/googleapis/google-cloud-go/issues/12470)) ( [67b0320](https://github.com/googleapis/google-cloud-go/commit/67b0320a54be1ba7bc64eeee47a9afff14faac5f))

### Java

#### [2.54.2](https://github.com/googleapis/java-bigquery/compare/v2.54.1...v2.54.2) (2025-08-26)

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.0 ( [#3939](https://github.com/googleapis/java-bigquery/issues/3939)) ( [794bf83](https://github.com/googleapis/java-bigquery/commit/794bf83e84efc0712638bebde5158777b9c89397))

**Bigtable**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-bigtable](https://github.com/googleapis/java-bigtable)

#### [2.65.1](https://github.com/googleapis/java-bigtable/compare/v2.65.0...v2.65.1) (2025-08-27)

##### Dependencies

- Update shared dependencies ( [#2664](https://github.com/googleapis/java-bigtable/issues/2664)) ( [841318b](https://github.com/googleapis/java-bigtable/commit/841318b2248dcda89d8482bc2e84c838bd8be8d0))

**Cloud Storage**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-storage](https://github.com/googleapis/java-storage)

#### [2.56.0](https://github.com/googleapis/java-storage/compare/v2.55.0...v2.56.0) (2025-08-25)

##### Features

- _breaking behavior_ rewrite Storage.blobAppendableUpload to be non-blocking and have improved throughput ( [#3231](https://github.com/googleapis/java-storage/issues/3231)) ( [7bd73d3](https://github.com/googleapis/java-storage/commit/7bd73d3104f5c47299f5a9c8d68dec82933eeda5))
- Add AppendableUploadWriteableByteChannel#flush() ( [#3261](https://github.com/googleapis/java-storage/issues/3261)) ( [950c56f](https://github.com/googleapis/java-storage/commit/950c56f0e622d75faff51257d5cbc9f3ddc7e1ce))
- Add MinFlushSizeFlushPolicy#withMaxPendingBytes(long) ( [#3231](https://github.com/googleapis/java-storage/issues/3231)) ( [7bd73d3](https://github.com/googleapis/java-storage/commit/7bd73d3104f5c47299f5a9c8d68dec82933eeda5))
- Add StorageChannelUtils to provide helper methods to perform blocking read/write to/from non-blocking channels ( [#3231](https://github.com/googleapis/java-storage/issues/3231)) ( [7bd73d3](https://github.com/googleapis/java-storage/commit/7bd73d3104f5c47299f5a9c8d68dec82933eeda5))

##### Bug Fixes

- Make FlushPolicy${Min,Max}FlushSizeFlushPolicy constructors private ( [#3217](https://github.com/googleapis/java-storage/issues/3217)) ( [7bd73d3](https://github.com/googleapis/java-storage/commit/7bd73d3104f5c47299f5a9c8d68dec82933eeda5))
- Update BlobAppendableUploadConfig and FlushPolicy.MinFlushSizeFlushPolicy to default to 4MiB minFlushSize and 16MiB maxPendingBytes ( [#3249](https://github.com/googleapis/java-storage/issues/3249)) ( [7bd73d3](https://github.com/googleapis/java-storage/commit/7bd73d3104f5c47299f5a9c8d68dec82933eeda5))
- Update otel integration to properly activate span context for lazy RPCs such as reads & writes ( [#3255](https://github.com/googleapis/java-storage/issues/3255)) ( [d6587f4](https://github.com/googleapis/java-storage/commit/d6587f42b65a586a2e3f30e0559975801726a812))

##### Dependencies

- Update actions/checkout action to v5 ( [#3239](https://github.com/googleapis/java-storage/issues/3239)) ( [33f024b](https://github.com/googleapis/java-storage/commit/33f024b1ae094bf3e3605e1a835cb55eb5c9e750))
- Update dependency com.google.apis:google-api-services-storage to v1-rev20250815-2.0.0 ( [#3245](https://github.com/googleapis/java-storage/issues/3245)) ( [87afe1a](https://github.com/googleapis/java-storage/commit/87afe1ac5f500053e4c0639d5b824304d03796f4))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.0 ( [#3250](https://github.com/googleapis/java-storage/issues/3250)) ( [0782e62](https://github.com/googleapis/java-storage/commit/0782e62fc9534e3cecfaaa4d78b58904ecf699d6))

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Python

### Changes for [google-cloud-storage](https://github.com/googleapis/python-storage)

#### [3.3.1](https://github.com/googleapis/python-storage/compare/v3.3.0...v3.3.1) (2025-08-25)

##### Bug Fixes

- Provide option to user to set entire object checksum at "initiate a resumable upload session" and send the same.( [#1525](https://github.com/googleapis/python-storage/issues/1525)) ( [a8109e0](https://github.com/googleapis/python-storage/commit/a8109e0d02c62542f1bea20373b53864fb776caa))
- Send part's checksum for XML MPU part upload ( [#1529](https://github.com/googleapis/python-storage/issues/1529)) ( [2ad77c7](https://github.com/googleapis/python-storage/commit/2ad77c7d949e84c515c051a0fd4b37b822788dd8))

**Cluster Toolkit**

Cluster Toolkit version v1.64.0 is available. This release introduces a
GKE Managed Lustre integration, allowing for high-performance, scalable storage
for your GKE clusters. The storage for A3 Ultra machine types now uses basic SSD
for improved performance. Additionally, this version includes improvements to
allow for alternative services for private service access. For more details on
these changes and other version updates, see the [release announcement on\
GitHub](https://github.com/GoogleCloudPlatform/cluster-toolkit/discussions/4589).

**Live Stream API**

You can now [distribute live stream content to remote endpoints](https://docs.cloud.google.com/livestream/docs/how-to/distribute-live-streams) by using the Secure Reliable Transport (SRT) protocol or the Real-Time Messaging Protocol (RTMP).

You can now [create AI-generated captions and translated captions](https://docs.cloud.google.com/livestream/docs/how-to/configure-captions-and-translations) for a live stream.

Added support for UHD (4K) inputs and outputs.

Added support for [H.265 (HEVC) inputs and outputs](https://docs.cloud.google.com/livestream/docs/how-to/create-channels#create_channel_h265), which allows for more efficient compression.

You can now generate Web Video Text Tracks format (WebVTT) subtitles from cea608 or cea708 embedded captions in the input stream.

You can now update the encryption key of your encrypted live stream contents while the channel is running.

You can now preview your input streams with ultra-low latency, which allows you to take corrective actions and maintain high-quality viewing experience for your viewers.

**Secret Manager**

**Automatic secret rotation with the Secret Manager add-on for Google Kubernetes Engine (GKE)**: You can configure the Secret Manager add-on to automatically rotate secrets so that secrets updated in Secret Manager after initial pod deployment are automatically and periodically pushed to the pod. This feature is now Generally available (GA).

For more information, see [Configure automatic rotation of secrets](https://cloud.google.com/secret-manager/docs/secret-manager-managed-csi-component#configure_automatic_rotation_of_secrets).

## August 31, 2025

**Google SecOps SIEM**

Release 6.3.59 is being rolled out to the first phase of regions as listed [here](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains internal and customer bug fixes.

**Google SecOps SOAR**

Release 6.3.59 is being rolled out to the first phase of regions as listed [here](https://docs.cloud.google.com/chronicle/docs/soar/overview-and-introduction/soar-gradual-release).

This release contains internal and customer bug fixes.

## August 30, 2025

**Google SecOps SIEM**

[Release 6.3.58](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#August_23_2025) is now available for all regions.

**Google SecOps SOAR**

[Release 6.3.58](https://docs.cloud.google.com/chronicle/docs/soar/release-notes#August_23_2025) is now available for all regions.

## August 29, 2025

**Anthos clusters on Azure**

The following Kubernetes versions are retired and are no longer available for creating new clusters:

- 1.31.4-gke.500
- 1.30.8-gke.100
- 1.29.12-gke.100

To create a cluster, use another available Kubernetes version.

**Artifact Registry**

The Container Analysis API now supports the option of returning partial results during region-down failure conditions when listing notes, listing occurrences, or generating vulnerability summaries. For more information, view the `returnPartialSuccess` parameter for the following requests:

- [v1.projects.locations.notes.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1/projects.locations.notes/list)
- [v1.projects.locations.occurrences.getVulnerabilitySummary](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1/projects.locations.occurrences/getVulnerabilitySummary)
- [v1.projects.locations.occurrences.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1/projects.locations.occurrences/list)
- [v1.projects.notes.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1/projects.notes/list)
- [v1.projects.occurrences.getVulnerabilitySummary](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1/projects.occurrences/getVulnerabilitySummary)
- [v1.projects.occurrences.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1/projects.occurrences/list)
- [v1beta1.projects.locations.notes.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1beta1/projects.locations.notes/list)
- [v1beta1.projects.locations.occurrences.getVulnerabilitySummary](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1beta1/projects.locations.occurrences/getVulnerabilitySummary)
- [v1beta1.projects.locations.occurrences.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1beta1/projects.locations.occurrences/list)
- [v1beta1.projects.notes.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1beta1/projects.notes/list)
- [v1beta1.projects.occurrences.getVulnerabilitySummary](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1beta1/projects.occurrences/getVulnerabilitySummary)
- [v1beta1.projects.occurrences.list](https://cloud.google.com/artifact-analysis/docs/reference/rest/v1beta1/projects.occurrences/list)

**Cloud DNS**

Monitoring your internet-bound DNS queries for malicious activity using advanced threat detection from DNS Armor is now available in [Preview](https://cloud.google.com/products#product-launch-stages).

For more information, see [Advanced threat detection overview](https://cloud.google.com/dns/docs/threat-detection).

**Cloud SQL for SQL Server**

[`Max degree of parallelism (MAXDOP)`](https://cloud.google.com/sql/docs/sqlserver/flags#max-degree-of-parallelism) is a Microsoft database flag available for use in Cloud SQL for SQL Server. This flag lets you limit the maximum number of threads used when running a single query in a parallel plan.

**Dataproc**

New [Dataproc on Compute Engine subminor image versions](https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-version-clusters):

- 2.0.147-debian10, 2.0.147-ubuntu18, 2.0.147-rocky8
- 2.1.96-debian11, 2.1.96-ubuntu20, 2.1.96-ubuntu20-arm, 2.1.96-rocky8
- 2.2.64-debian12, 2.2.64-ubuntu22, 2.2.64-ubuntu22-arm, 2.2.64-rocky9
- 2.3.10-debian12, 2.3.10-ubuntu22, 2.3.10-ubuntu22-arm, 2.3.10-ml-ubuntu22, 2.3.10-rocky9

New [Dataproc Serverless for Spark runtime versions:](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/dataproc-serverless-versions)

- 1.2.59
- 2.2.59
- 2.3.10

**Document AI**

Derived entity and signature detection are now supported in [Custom\
Extractor](https://docs.cloud.google.com/document-ai/docs/ce-with-genai) models `pretrained-foundation-model-v1.4-2025-02-05`
as General Availability [(GA)](https://cloud.google.com/products/#product-launch-stages),
and `pretrained-foundation-model-v1.5-2025-05-05` and `pretrained-foundation-model-v1.5-pro-2025-06-20`
as Preview.

Signature detection lets you identify handwritten signatures by using visual
cues in the document. Derived entity detection lets you deduce entities by
inference without requiring the value to be explicitly present in the text. You
can use this feature to deduce the country in an address, counting items in a
table, or detecting if an ID is fake.

These can be enabled in the console when creating new labels or by using the
[`DocumentSchema.EntityType`](https://docs.cloud.google.com/document-ai/docs/reference/rpc/google.cloud.documentai.v1#entitytype)
resource in the API.

For more information, read [Custom extractor with derived\
fields](https://docs.cloud.google.com/document-ai/docs/ce-derived-signature), and [choose label\
attributes](https://docs.cloud.google.com/document-ai/docs/create-dataset#choose_label_attributes).

**Google Cloud Contact Center as a Service**

Fixed an issue where the Android SDK wouldn't minimize when an end-user clicked a deep link.

**Google Kubernetes Engine**

A fix is available for an issue with Cloud Storage FUSE CSI driver that could
cause Pod to be stuck during startup after a node restart event.
Cloud Storage FUSE CSI driver now gracefully handles a node restart behavior.

The fix is available in the following GKE versions:

- 1.32.6-gke.1125000 and later
- 1.33.1-gke.1959000 and later

**Google SecOps**

**MITRE ATT&CK coverage dashboard is now available**

**This feature is currently in Preview.**

The new [MITRE ATT&CK coverage dashboard](https://docs.cloud.google.com/chronicle/docs/detection/mitre-dashboard) lets you measure your security posture against the MITRE ATT&CK framework, helping you:

- Assess threat coverage
- Identify gaps
- Prioritize security efforts

**Google SecOps SIEM**

**MITRE ATT&CK coverage dashboard is now available**

**This feature is currently in Preview.**

The new [MITRE ATT&CK coverage dashboard](https://docs.cloud.google.com/chronicle/docs/detection/mitre-dashboard) lets you measure your security posture against the MITRE ATT&CK framework, helping you:

- Assess threat coverage
- Identify gaps
- Prioritize security efforts

**MITRE ATT&CK coverage dashboard is now available**

**This feature is currently in Preview.**

The new [MITRE ATT&CK coverage dashboard](https://docs.cloud.google.com/chronicle/docs/detection/mitre-dashboard) lets you measure your security posture against the MITRE ATT&CK framework, helping you:

- Assess threat coverage
- Identify gaps
- Prioritize security efforts

**Manufacturing Data Engine**

### Release 1.5.1

This release is a **critical update** if you have an existing deployment of MDE version 1.5.0. This release resolves a bug regarding materialization of metadata instances created prior to MDE 1.5.0. This release also includes other minor improvements and bug fixes.

**Release signature**

```
b0fc163
1.5.1
ffb87d39d343c20abebd2f52df74a2d3

```

- **Fix (417666631):** Fixed an issue with metadata materialization for metadata instances that had been created prior to migrating to MDE 1.5.0.
- **Fix (420921890):** Fixed an error when attempting to update an instance tag metadata and saved it for instances that had been created prior to migrating to MDE 1.5.0.
- **Fix (423535516)**: Fixed inconsistent API response codes when trying to delete non-existing entities.
- **Fix (383519276)**: Fixed missing fields in MDE logging and added more details to make troubleshooting easier.
- **Fix (424077359)**: Fixed instance bucket creation through API. It now adds default `createdTime` as the time when the API call was received.
- **Fix (422991109 and 424084607)**: Fixed `ghost` deletion of Types and Metadata Buckets after removing a configuration package.
- **Fix (423859259)**: Fixed removal of BigQuery views when a Type is manually deleted.
- **Fix (406803212)**: Fixed wrong version materialization on MDE system tables.
- **Fix (407015039)**: Fixed `Delete` button in MDE UI when the system is in PROD mode (Production mode).
- **Fix (435653743)**: Fixed missing Grafana Terraform module.

- **Improvement (427447932)**: Brought Docker images to versions without vulnerabilities reported at the time of the release.
- **Improvement (361290775)**: Modified Terraform deployment scripts to enforce TLS v1.2 for an external MDE UI Load Balancer.

- **Improvement (407009198)**: Improved the error handling when `upload` and `parsing` configuration packages.
- **Improvement (423531705):** Improved MDE logging for BigQuery sink related operations.
- **Improvement (423530033):** Improved manifest validation on configuration package uploads.
- **Improvement (423554635)**: Added `CreatedAt` column with default sorting on the MDE UI configuration packages page.
- **Improvement (430962108):** Added more sorting options on the MDE UI _Configurations_ and _Metadata Instances_ pages.
- **Improvement (423531714)**: Various improvements on Helm charts, including image tag management, and k8s secrets/configmaps.
- **Improvement (407037164)**: More descriptive message added to MDE UI to confirm Type deletion.

**Memorystore for Redis Cluster**

You can now [simulate maintenance events](https://cloud.google.com/memorystore/docs/cluster/simulate-maintenance) on your clusters in Memorystore for Redis Cluster. This feature helps you test how your application behaves during a maintenance event by triggering a simulation of the operations that occur during maintenance. This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Memorystore for Valkey**

You can now [simulate maintenance events](https://cloud.google.com/memorystore/docs/valkey/simulate-maintenance) on your Memorystore for Valkey instances. This feature helps you test how your application behaves during a maintenance event by triggering a simulation of the operations that occur during maintenance. This feature is available in [Preview](https://cloud.google.com/products#product-launch-stages).

**Network Connectivity Center**

Static routes for Network Connectivity Center are available in [GA](https://cloud.google.com/products#product-launch-stages).

You can use static routes to define the next hop along the path that network traffic takes to reach a given destination. For more information about using static routes with Network Connectivity Center, see the
[Static routes overview](https://cloud.google.com/network-connectivity/docs/network-connectivity-center/concepts/static-routes-overview).

**Sensitive Data Protection**

The August 25 release note announcing the release of the `DOCUMENT_TYPE/FINANCE/INVOICE` and `DOCUMENT_TYPE/MEDICAL/RECORD` infoType detectors was published in error. These infotypes are not available.

**Spanner**

A monthly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Go

### Changes for [spanner/admin/database/apiv1](https://github.com/googleapis/google-cloud-go/tree/main/spanner/admin/database/apiv1)

#### [1.84.0](https://github.com/googleapis/google-cloud-go/compare/spanner/v1.83.0...spanner/v1.84.0) (2025-08-05)

##### Features

- **spanner/adapter:** Add last field in AdaptMessageResponse for internal optimization usage ( [c574e28](https://github.com/googleapis/google-cloud-go/commit/c574e287f49cc1c3b069b35d95b98da2bc9b948f))
- **spanner/admin/database:** Proto changes for an internal api ( [eeb4b1f](https://github.com/googleapis/google-cloud-go/commit/eeb4b1fe8eb83b73ec31b0bd46e3704bdc0212c3))
- **spanner:** A new field `snapshot_timestamp` is added to message `.google.spanner.v1.CommitResponse` ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** Add Google Cloud standard otel attributes ( [#11652](https://github.com/googleapis/google-cloud-go/issues/11652)) ( [f59fcff](https://github.com/googleapis/google-cloud-go/commit/f59fcfffdfcd01ef5b436b76fa83351e2b695920))

##### Bug Fixes

- **spanner:** Context cancel in traces in case of skipping trailers ( [#12635](https://github.com/googleapis/google-cloud-go/issues/12635)) ( [509dc90](https://github.com/googleapis/google-cloud-go/commit/509dc90cd13061f8302d20451af1d9f7e186641f))
- **spanner:** Enforce only one resource header ( [#12618](https://github.com/googleapis/google-cloud-go/issues/12618)) ( [4e04b7e](https://github.com/googleapis/google-cloud-go/commit/4e04b7efd68a979837f78d94ac1dbc930c2e5efb))
- **spanner:** Fix blind retry for ResourceExhausted ( [#12523](https://github.com/googleapis/google-cloud-go/issues/12523)) ( [f9b6e88](https://github.com/googleapis/google-cloud-go/commit/f9b6e88bd3fce735ea58f70e3a7634837886d393))
- **spanner:** Remove stream wrapper for direct path check ( [#12622](https://github.com/googleapis/google-cloud-go/issues/12622)) ( [88a36cd](https://github.com/googleapis/google-cloud-go/commit/88a36cdfb7f7d1d265f45ed8795b6c08915fe183))

##### Documentation

- **spanner:** A comment for enum value `OPTIMISTIC` in enum `ReadLockMode` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for enum value `PESSIMISTIC` in enum `ReadLockMode` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for enum value `READ_LOCK_MODE_UNSPECIFIED` in enum `ReadLockMode` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for field `commit_stats` in message `.google.spanner.v1.CommitResponse` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for field `exclude_txn_from_change_streams` in message `.google.spanner.v1.TransactionOptions` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for field `multiplexed_session_previous_transaction_id` in message `.google.spanner.v1.TransactionOptions` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for field `precommit_token` in message `.google.spanner.v1.CommitResponse` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for message `.google.spanner.v1.MultiplexedSessionPrecommitToken` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))
- **spanner:** A comment for message `.google.spanner.v1.TransactionOptions` is changed ( [ac4970b](https://github.com/googleapis/google-cloud-go/commit/ac4970b5a6318dbfcdca7da5ee256852ca49ea23))

#### [1.84.1](https://github.com/googleapis/google-cloud-go/compare/spanner/v1.84.0...spanner/v1.84.1) (2025-08-06)

##### Features

- **spanner:** Release 1.84.1 ( [#12663](https://github.com/googleapis/google-cloud-go/issues/12663)) ( [8b410ec](https://github.com/googleapis/google-cloud-go/commit/8b410ec689591a591aecb46831f2f50706cb973f))

##### Miscellaneous Chores

- **spanner:** Release 1.84.1 ( [#12665](https://github.com/googleapis/google-cloud-go/issues/12665)) ( [a1ce8c2](https://github.com/googleapis/google-cloud-go/commit/a1ce8c26651e7a0ba4f1b20aba4c0fefbab0b972))

**DO NOT USE**
This version is retracted due to https://github.com/googleapis/google-cloud-go/issues/12659, use version >=v1.84.1

### Java

### Changes for [google-cloud-spanner](https://github.com/googleapis/java-spanner)

#### [6.98.0](https://github.com/googleapis/java-spanner/compare/v6.97.1...v6.98.0) (2025-07-31)

##### Features

- Proto changes for an internal api ( [675e90b](https://github.com/googleapis/java-spanner/commit/675e90b4582b4fc968118121e6c23ec98ee178e9))
- **spanner:** A new field `snapshot_timestamp` is added to message `.google.spanner.v1.CommitResponse` ( [675e90b](https://github.com/googleapis/java-spanner/commit/675e90b4582b4fc968118121e6c23ec98ee178e9))
- Support Exemplar ( [#3997](https://github.com/googleapis/java-spanner/issues/3997)) ( [fcf0a01](https://github.com/googleapis/java-spanner/commit/fcf0a0182a33f229e865e4593635efaed34d6dac))
- Use multiplex sessions for RW and Partition Ops ( [#3996](https://github.com/googleapis/java-spanner/issues/3996)) ( [a882204](https://github.com/googleapis/java-spanner/commit/a882204e07a2084b228c14fb37ac53e4e33d0f59))

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.60.2 ( [675e90b](https://github.com/googleapis/java-spanner/commit/675e90b4582b4fc968118121e6c23ec98ee178e9))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.50.2 ( [#4004](https://github.com/googleapis/java-spanner/issues/4004)) ( [986c0e0](https://github.com/googleapis/java-spanner/commit/986c0e07fddecd51cd310a9759ce1d41c1f5c657))

#### [6.98.1](https://github.com/googleapis/java-spanner/compare/v6.98.0...v6.98.1) (2025-08-11)

##### Bug Fixes

- Add missing span.end calls for AsyncTransactionManager ( [#4012](https://github.com/googleapis/java-spanner/issues/4012)) ( [1a4adb4](https://github.com/googleapis/java-spanner/commit/1a4adb4d70c3a3822fa6bda93d689f2dae1835fa))
- **deps:** Update the Java code generator (gapic-generator-java) to 2.61.0 ( [8156ef3](https://github.com/googleapis/java-spanner/commit/8156ef31d93932c14f9fdd13c8c5e5b7ce370ba5))

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.51.0 ( [#4013](https://github.com/googleapis/java-spanner/issues/4013)) ( [4e90c29](https://github.com/googleapis/java-spanner/commit/4e90c29ce3447d14411368e45a39c7b0965cb40a))

### Node.js

### Changes for [@google-cloud/spanner](https://github.com/googleapis/nodejs-spanner)

#### [8.1.0](https://github.com/googleapis/nodejs-spanner/compare/v8.0.0...v8.1.0) (2025-07-28)

##### Features

- Add Custom OpenTelemetry Exporter in for Service Metrics ( [#2272](https://github.com/googleapis/nodejs-spanner/issues/2272)) ( [610d1b9](https://github.com/googleapis/nodejs-spanner/commit/610d1b989ba186c0758791343deaa7f683c4bd26))
- Add methods from gax to cache proto root and process custom error details ( [#2330](https://github.com/googleapis/nodejs-spanner/issues/2330)) ( [1b3931a](https://github.com/googleapis/nodejs-spanner/commit/1b3931a799bdd052adc91703e59e1d0c83270065))
- Add metrics tracers ( [#2319](https://github.com/googleapis/nodejs-spanner/issues/2319)) ( [192bf2b](https://github.com/googleapis/nodejs-spanner/commit/192bf2bb603bca4ac481fcfd1f04974173adc6a1))
- Add support for AFE latency metrics ( [#2348](https://github.com/googleapis/nodejs-spanner/issues/2348)) ( [0666f05](https://github.com/googleapis/nodejs-spanner/commit/0666f05d589e2f229b44dffae8e9649220bccf8b))
- Add throughput\_mode to UpdateDatabaseDdlRequest to be used by Spanner Migration Tool. See https://github.com/GoogleCloudPlatform/spanner-migration-tool ( [#2304](https://github.com/googleapis/nodejs-spanner/issues/2304)) ( [a29af56](https://github.com/googleapis/nodejs-spanner/commit/a29af56ae3c31f07115cb938bcf3f0f77241b725))
- Operation, Attempt, and GFE metrics ( [#2328](https://github.com/googleapis/nodejs-spanner/issues/2328)) ( [646e6ea](https://github.com/googleapis/nodejs-spanner/commit/646e6ea6f1dc5fa1937e512ae9e81ae4d2637ed0))
- Proto changes for an internal api ( [#2356](https://github.com/googleapis/nodejs-spanner/issues/2356)) ( [380e770](https://github.com/googleapis/nodejs-spanner/commit/380e7705a23a692168db386ba5426c91bf1587b6))
- **spanner:** A new field `snapshot_timestamp` is added to message `.google.spanner.v1.CommitResponse` ( [#2350](https://github.com/googleapis/nodejs-spanner/issues/2350)) ( [0875cd8](https://github.com/googleapis/nodejs-spanner/commit/0875cd82e99fa6c95ab38807e09c5921303775f8))
- **spanner:** Add new change\_stream.proto ( [#2315](https://github.com/googleapis/nodejs-spanner/issues/2315)) ( [57d67be](https://github.com/googleapis/nodejs-spanner/commit/57d67be2e3b6d6ac2a8a903acf8613b27a049c3b))
- **spanner:** Add tpc support ( [#2333](https://github.com/googleapis/nodejs-spanner/issues/2333)) ( [a381cab](https://github.com/googleapis/nodejs-spanner/commit/a381cab92c31373a6a10edca0f8a8bdfc4415e4b))
- Track precommit token in r/w apis(multiplexed session) ( [#2312](https://github.com/googleapis/nodejs-spanner/issues/2312)) ( [3676bfa](https://github.com/googleapis/nodejs-spanner/commit/3676bfa60725c43f85a04ead87943be92e4a99f0))

##### Bug Fixes

- Docs-test ( [#2297](https://github.com/googleapis/nodejs-spanner/issues/2297)) ( [61c571c](https://github.com/googleapis/nodejs-spanner/commit/61c571c729c2a065df6ff166db784a6e6eaef74d))
- Ensure context propagation works in Node.js 22 with async/await ( [#2326](https://github.com/googleapis/nodejs-spanner/issues/2326)) ( [e8cdbed](https://github.com/googleapis/nodejs-spanner/commit/e8cdbedd55f049b8c7766e97388ed045fedd1b4e))
- Pass the Span correctly ( [#2332](https://github.com/googleapis/nodejs-spanner/issues/2332)) ( [edaee77](https://github.com/googleapis/nodejs-spanner/commit/edaee7791b2d814f749ed35119dd705924984a78))
- System test against emulator ( [#2339](https://github.com/googleapis/nodejs-spanner/issues/2339)) ( [2a6af4c](https://github.com/googleapis/nodejs-spanner/commit/2a6af4c36484f44929a2fac80d8f225dad5d702c))
- Unhandled exceptions from gax ( [#2338](https://github.com/googleapis/nodejs-spanner/issues/2338)) ( [6428bcd](https://github.com/googleapis/nodejs-spanner/commit/6428bcd2980852c1bdbc4c3d0ab210a139e5f193))

##### Performance Improvements

- Skip gRPC trailers for StreamingRead & ExecuteStreamingSql ( [#2313](https://github.com/googleapis/nodejs-spanner/issues/2313)) ( [8bd0781](https://github.com/googleapis/nodejs-spanner/commit/8bd0781e8b434a421f0e0f3395439a5a86c7847c))

### Python

### Changes for [google-cloud-spanner](https://github.com/googleapis/python-spanner)

#### [3.57.0](https://github.com/googleapis/python-spanner/compare/v3.56.0...v3.57.0) (2025-08-14)

##### Features

- Support configuring logger in dbapi kwargs ( [#1400](https://github.com/googleapis/python-spanner/issues/1400)) ( [ffa5c9e](https://github.com/googleapis/python-spanner/commit/ffa5c9e627583ab0635dcaa5512b6e034d811d86))

**Vertex AI Workbench**

**M132 release**

The M132 release of Vertex AI Workbench instances includes the following:

- The new scheduler Jupyter plugin ( `scheduler-jupyter-plugin`) is now preinstalled in the Jupyterlab 4 environment, with support for both the Cloud Composer and Vertex AI notebook schedulers.

- Updated the Dataproc JupyterLab plugin ( `dataproc-jupyter-plugin`) to version 0.1.90.

- Patched bugs related to the managed end user credentials feature (Preview), resolving an incompatibility with listing Dataproc remote kernels.

- Patched a bug that caused instances with disabled proxy access to get stuck in provisioning.

- Removed the archived Debian 11 backports repository, resolving an issue with running `apt update` within the instance.


## August 28, 2025

**BigQuery**

For additional layers of security and control, you can now use query templates to predefine and limit the queries that can be run in data clean rooms. For more information, see [Use query templates](https://docs.cloud.google.com/bigquery/docs/query-templates). This feature is in [preview](https://cloud.google.com/products#product-launch-stages).

**Bigtable**

Bigtable tools are available in [Agent Development Kit (ADK)](https://google.github.io/adk-docs/). With these tools, you can build AI agents that can interact with Bigtable data and metadata in the following ways:

- Obtain metadata about Bigtable tables and instances.
- Execute LLM-powered SQL queries.

**Cloud Data Fusion**

The ServiceNow plugin version 1.2.7 is available in Cloud Data Fusion version 6.10.1. This release includes the following change:

- Fixed an issue related to schema backward compatibility while upgrading from plugin version 1.1.0 ( [PLUGIN-1902](https://cdap.atlassian.net/browse/PLUGIN-1902)).

**Cloud Storage**

Beginning October 31, 2025, if you set an object's `age` condition to a value of `0` when setting Object Lifecycle Management rules, the condition is satisfied at midnight UTC after the object is created, which helps reduce unintended data loss. To learn more about the `age` condition, see [Lifecycle conditions](https://cloud.google.com/storage/docs/lifecycle#conditions).

**Compute Engine**

**Generally available:** [M4 memory-optimized hypermem VMs](https://docs.cloud.google.com/compute/docs/memory-optimized-machines#m4_series) are now generally available. These smaller machine types expand the memory-optimized family to allow for greater flexibility in matching your specific application needs. Hypermem VMs have a GB/vCPU ratio of 15.5:1 and are offered in the following sizes:

- m4-hypermem-16
- m4-hypermem-32
- m4-hypermem-64

See the [Regions and zones](https://docs.cloud.google.com/compute/docs/regions-zones) page to learn where you can create M4 VMs.

**Gemini Enterprise**

**Google NotebookLM Enterprise: Generate podcasts using the Podcast API (GA with allowlist)**

Use a standalone API to programmatically generate NotebookLM-style podcasts. No data store required; provide the source content directly to the [Podcast API](https://cloud.google.com/agentspace/docs/reference/rest/v1/projects.locations.podcasts.operations).

This feature is available to select Google Cloud customers (GA with allowlist). For more information, see [Generate podcasts (API method)](https://cloud.google.com/agentspace/notebooklm-enterprise/docs/podcast-api).

**Google Cloud VMware Engine**

VMware Engine `ve2` nodes are now available in the London, England, Europe region ( `europe-west2-a`).

**Google Distributed Cloud (software only) for VMware**

Google Distributed Cloud (software only) for VMware 1.32.400-gke.68 is now available for [download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/downloads). To upgrade, see [Upgrade a cluster](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/upgrading). Distributed Cloud 1.32.400-gke.68 runs on Kubernetes v1.32.7-gke.200.

If you are using a third-party storage vendor, check the [GDC Ready storage partners](https://docs.cloud.google.com/kubernetes-engine/enterprise/docs/resources/partner-storage) document to make sure the storage vendor has already passed the qualification for this release.

After a release, it takes approximately 7 to 14 days for the version to become available for use with [GKE On-Prem API clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/how-to/cluster-lifecycle-management-tools): the Google Cloud console, the gcloud CLI, and Terraform.

The following issues were fixed in 1.32.400-gke.68:

- Fixed vulnerabilities listed in [Vulnerability fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/vmware/docs/vulnerabilities).

**Google Distributed Cloud (software only) for bare metal**

Google Distributed Cloud for bare metal 1.32.400-gke.68 is now available for
[download](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/downloads).
To upgrade, see [Upgrade\
clusters](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/how-to/upgrade).
Google Distributed Cloud for bare metal 1.32.400-gke.68 runs on Kubernetes
v1.32.7-gke.200.

After a release, it takes approximately 7 to 14 days for the version to become
available for installations or upgrades with the [GKE On-Prem API\
clients](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/installing/cluster-lifecycle-management-tools):
the Google Cloud console, the gcloud CLI, and Terraform.

If you use a third-party storage vendor, check the [Ready storage\
partners](https://docs.cloud.google.com/anthos/docs/resources/partner-storage)
document to make sure the storage vendor has already passed the qualification
for this release of Google Distributed Cloud for bare metal.

The following issues were fixed in 1.32.400-gke.68:

- Fixed an issue that caused the Ansible playbook for handling
Customer-Acquired Licenses (CAL) to fail and not complete.

- Fixed vulnerabilities listed in [Vulnerability\
fixes](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/vulnerabilities).


For information about the latest known issues, see [Google Distributed Cloud for\
bare metal known\
issues](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/troubleshooting/known-issues)
in the Troubleshooting section.

**Google Kubernetes Engine**

You can now run GPU workloads on Confidential GKE Nodes with the A3 High
machine type and NVIDIA H100 GPUs. This feature is available in
GKE version 1.32.2-gke.1297000 and later for manual GPU driver
installation, and in version 1.33.3-gke.1392000 and later for automatic driver
installation. This enables stronger data protection and integrity for
GPU-accelerated computations running within GKE clusters and
nodes. This feature is in General Availability.

For more information, see [Encrypt GPU workload data in use with Confidential GKE Nodes](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-confidential-nodes).

GKE version 1.33.0-gke.1276000 and later remediate a low severity
vulnerability, in which an attacker with the ability to patch Node resources by
using the Kubernetes API could change specific node labels in clusters that use
Workload Identity Federation for GKE. This could result in the attacker gaining
access to node metadata, such as the IAM service account.
To remediate this
vulnerability, a validation policy is enforced that prevents unauthorized
modifications to the node labels that control metadata protection.

**Google SecOps**

**Composite detections for MITRE ATT&CK**

The [Curated Detections](https://docs.cloud.google.com/chronicle/docs/detection/use-curated-detections) feature has been enhanced with new [composite rules](https://docs.cloud.google.com/chronicle/docs/detection/composite-rules) that define chains of MITRE ATT&CK tactics and techniques.

These powerful new rule packs are now in public preview for customers with a [Google SecOps Enterprise or Enterprise Plus license](https://docs.cloud.google.com/security/products/security-operations).

To learn more, a companion blog post will be published on the [Google Security Cloud Community](https://security.googlecloudcommunity.com/) on September 9, 2025.

**Google SecOps SIEM**

**Composite detections for MITRE ATT&CK**

The [Curated Detections](https://docs.cloud.google.com/chronicle/docs/detection/use-curated-detections) feature has been enhanced with new [composite rules](https://docs.cloud.google.com/chronicle/docs/detection/composite-rules) that define chains of MITRE ATT&CK tactics and techniques.

These powerful new rule packs are now in public preview for customers with a [Google SecOps Enterprise or Enterprise Plus license](https://docs.cloud.google.com/security/products/security-operations).

To learn more, a companion blog post will be published on the [Google Security Cloud Community](https://security.googlecloudcommunity.com/) on September 9, 2025.

**Composite detections for MITRE ATT&CK**

The [Curated Detections](https://docs.cloud.google.com/chronicle/docs/detection/use-curated-detections) feature has been enhanced with new [composite rules](https://docs.cloud.google.com/chronicle/docs/detection/composite-rules) that define chains of MITRE ATT&CK tactics and techniques.

These powerful new rule packs are now in public preview for customers with a [Google SecOps Enterprise or Enterprise Plus license](https://docs.cloud.google.com/security/products/security-operations).

To learn more, a companion blog post will be published on the [Google Security Cloud Community](https://security.googlecloudcommunity.com/) on September 9, 2025.

**Looker Studio**

**Vertical stacking in responsive reports**

Responsive reports now support vertical stacking. You can add multiple components to a column within a section.

**Managed Lustre**

You can now increase the storage capacity of your Managed Lustre instances after they've been created.

See [Increase the capacity of a Managed Lustre instance](https://cloud.google.com/managed-lustre/docs/increase-capacity).

**Organization Policy**

Certain Organization Policy [managed constraints](https://cloud.google.com/resource-manager/docs/organization-policy/overview#managed-constraints) that were released on August 21, 2025 were not functioning as intended. The Organization Policy Service evaluated these constraints as if the `effectiveInstanceMetadata` field of the resources that they were enforced on was empty, causing them to always evaluate to either allow or deny access to the resource.

The following managed constraints were evaluated to always allow creation of resources where they were enforced:

- `constraints/compute.managed.disableGuestAttributesAccess`
- `constraints/compute.managed.disableSerialPortAccess`
- `constraints/compute.managed.disableSerialPortLogging`

The following managed constraints were evaluated to always block creation of resources where they were enforced:

- `constraints/compute.managed.disallowGlobalDns`
- `constraints/compute.managed.requireOsConfig`
- `constraints/compute.managed.requireOsLogin`

This issue has been corrected, and these constraints now properly evaluate the `effectiveInstanceMetadata` field to determine whether resource creation should be allowed or blocked.

**Resource Manager**

Certain Organization Policy [managed constraints](https://cloud.google.com/resource-manager/docs/organization-policy/overview#managed-constraints) that were released on August 21, 2025 were not functioning as intended. The Organization Policy Service evaluated these constraints as if the `effectiveInstanceMetadata` field of the resources that they were enforced on was empty, causing them to always evaluate to either allow or deny access to the resource.

The following managed constraints were evaluated to always allow creation of resources where they were enforced:

- `constraints/compute.managed.disableGuestAttributesAccess`
- `constraints/compute.managed.disableSerialPortAccess`
- `constraints/compute.managed.disableSerialPortLogging`

The following managed constraints were evaluated to always block creation of resources where they were enforced:

- `constraints/compute.managed.disallowGlobalDns`
- `constraints/compute.managed.requireOsConfig`
- `constraints/compute.managed.requireOsLogin`

This issue has been corrected, and these constraints now properly evaluate the `effectiveInstanceMetadata` field to determine whether resource creation should be allowed or blocked.

**reCAPTCHA**

Transaction Defense Reasons [is generally available](https://cloud.google.com/products#product-launch-stages). This feature enhances transparency by providing clear, human-readable explanations for why a particular transaction receives a high transaction risk score. The reasons help you better understand the risk assessments and take more informed actions to protect against fraud.

For more information, see [Risk reason](https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments#riskreason).

We've enhanced the reCAPTCHA Admin console to provide a more intuitive interface for configuring risk score thresholds. These improvements help you define how to act on different risk scores. You can also get a better understanding of the transactions that will exceed the threshold which can help in deciding what you allow, block or further reviewing transactions.

For more information, see [Protect payment transactions with Fraud Prevention](https://docs.cloud.google.com/recaptcha/docs/fraud-prevention).

## August 27, 2025

**Apigee APIM Operator**

| Bug ID | Description |
| --- | --- |
| **427752569** | **Security fix for Apigee infrastructure.** This addresses the following vulnerabilities: - [CVE-2025-22872](https://nvd.nist.gov/vuln/detail/CVE-2025-22872) - [CVE-2025-22870](https://nvd.nist.gov/vuln/detail/CVE-2025-22870) - [CVE-2025-22868](https://nvd.nist.gov/vuln/detail/CVE-2025-22868) - [CVE-2025-22869](https://nvd.nist.gov/vuln/detail/CVE-2025-22869) |

On August 27, 2025, we released an updated version of Apigee (1-15-0-apigee-9).

| Bug ID | Description |
| --- | --- |
| **420901514** | **Enhanced WebSocket authentication.** |
| **429245088** | **Implemented option to override endpoints in the PublishMessage policy.** |
| **405039175** | **Resolved issue causing duplicate x-b3-\* headers when Distributed Trace is enabled.** |
| **378686709** | **Resolved issue causing unexpected `404` errors when using wildcards in proxy basepaths.** |
| **429245268** | **Implemented option to override endpoints in the MessageLogging policy.** |
| **N/A** | **Updates to security infrastructure and libraries.** |

**Apigee X**

| Bug ID | Description |
| --- | --- |
| **427752569** | **Security fix for Apigee infrastructure.** This addresses the following vulnerabilities: - [CVE-2025-22872](https://nvd.nist.gov/vuln/detail/CVE-2025-22872) - [CVE-2025-22870](https://nvd.nist.gov/vuln/detail/CVE-2025-22870) - [CVE-2025-22868](https://nvd.nist.gov/vuln/detail/CVE-2025-22868) - [CVE-2025-22869](https://nvd.nist.gov/vuln/detail/CVE-2025-22869) |

On August 27, 2025, we released an updated version of Apigee (1-15-0-apigee-9).

| Bug ID | Description |
| --- | --- |
| **420901514** | **Enhanced WebSocket authentication.** |
| **429245088** | **Implemented option to override endpoints in the PublishMessage policy.** |
| **405039175** | **Resolved issue causing duplicate x-b3-\* headers when Distributed Trace is enabled.** |
| **378686709** | **Resolved issue causing unexpected `404` errors when using wildcards in proxy basepaths.** |
| **429245268** | **Implemented option to override endpoints in the MessageLogging policy.** |
| **N/A** | **Updates to security infrastructure and libraries.** |

**Audit Manager**

Audit Manager lets you [download Google Cloud compliance documents](https://docs.cloud.google.com/audit-manager/docs/download_compliance_documents). You can use these documents to better understand how Google addresses its responsibilities to meet the requirements of various regulatory frameworks.

**Backup and DR**

Announcing the 30-Day Introductory Trial for Google Cloud Backup and DR Service

You can now activate a 30-day, full-featured introductory trial of the Backup and DR Service on any project that does not have an active Backup and DR configuration. The trial provides a hands-on experience with all features, from centralized management to our advanced immutable backup vault, without any initial commitment.

**Cloud Data Fusion**

Cloud Data Fusion version 6.11.1 is [generally available (GA)](https://cloud.google.com/products#product-launch-stages). This release includes the following features:

- Added support for HTTP access tokens (Bearer authentication) in Bitbucket Server for [source control management](https://docs.cloud.google.com/data-fusion/docs/how-to/source-control-management) ( [CDAP-21049](https://cdap.atlassian.net/browse/CDAP-21049)).
- A new API is available to retrieve the application count for each namespace ( [CDAP-21161](https://cdap.atlassian.net/browse/CDAP-21161)).

Changes in Cloud Data Fusion 6.11.1:

- The Java runtime environment is upgraded from Java 8 to Java 11 ( [CDAP-21184](https://cdap.atlassian.net/browse/CDAP-21184)).
- To create ephemeral Dataproc clusters, Cloud Data Fusion uses the Dataproc 2.3 image by default ( [CDAP-21187](https://cdap.atlassian.net/browse/CDAP-21187)).
- The pipeline JSON size limit for creating new pipelines and importing pipelines as JSON is increased to 5MB (previously 2MB) ( [CDAP-21194](https://docs.cloud.google.com/release-notes/CDAP-21194)).
- On the Pipeline details page, the inbound triggers sidebar features a paginated list of pipelines where you can select the pipelines you want to add to the trigger. Additionally, a refresh button is added to update the existing list of triggers and pipelines ( [CDAP-21195](https://cdap.atlassian.net/browse/CDAP-21195)).

Fixed in Cloud Data Fusion 6.11.1:

- To prevent storage issues on static Dataproc clusters, temporary pipeline data is automatically deleted after a successful run ( [CDAP-21076](https://cdap.atlassian.net/browse/CDAP-21076)).
- Fixed an issue that prevented [Expression Language (EL)](https://github.com/data-integrations/wrangler/blob/develop/wrangler-core/src/main/java/io/cdap/wrangler/expression/EL.java) from being used within user-defined directives ( [CDAP-21204](https://cdap.atlassian.net/browse/CDAP-21204)).
- Fixed an issue where a pipeline would fail when reading an encrypted file from Cloud Storage using Tink ( [PLUGIN-1717](https://cdap.atlassian.net/browse/PLUGIN-1717)).

Dataproc 2.0 is no longer supported in Cloud Data Fusion version 6.11.1 and later.

**Cloud Trace**

You can now create and manage the trace scope programmatically. This feature
is in Public Preview. For more information, see the following documents:

- [Create and manage trace scopes](https://docs.cloud.google.com/trace/docs/trace-scope/create-and-manage)
- [Trace scopes API overview](https://docs.cloud.google.com/stackdriver/docs/reference/observability/api/rest/v1/projects.locations.traceScopes)

**Dataflow**

Dataflow supports TPUs, Google's custom-designed AI accelerators that are optimized for large-scale AI/ML workloads. This feature lets you accelerate inference workloads on frameworks like PyTorch, JAX, and TensorFlow. This feature is [generally available](https://cloud.google.com/products#product-launch-stages) with an allowlist. For more information, see [Dataflow support for TPUs](https://cloud.google.com/dataflow/docs/tpu/tpu-support).

Dataflow supports [_specifically targeted_ reservations](https://cloud.google.com/compute/docs/instances/reservations-overview#consumption-type) for pipelines using accelerators (GPUs or TPUs). This functionality is generally available with an allowlist. For more information, see [Use Compute Engine reservations with Dataflow](https://cloud.google.com/dataflow/docs/guides/compute-engine-reservations.md#reservations-accelerators).

Dataflow supports NVIDIA® H100 and NVIDIA® H100 Mega GPU types. For more information, see [Dataflow support for GPUs](https://cloud.google.com/dataflow/docs/gpu/gpu-support).

**Google Kubernetes Engine**

#### (2025-R36) Version updates

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2547000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1756000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2507000
 - 1.28.15-gke.2564000
 - 1.29.15-gke.1686000
 - 1.29.15-gke.1773000
 - 1.30.12-gke.1414000
 - 1.31.11-gke.1064000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2527000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2527000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1713000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

#### (2025-R36) Version updates

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1372000
 - 1.31.10-gke.1067000
 - 1.31.11-gke.1064000
 - 1.31.11-gke.1135000
 - 1.32.6-gke.1096000
 - 1.32.8-gke.1005000
 - 1.33.2-gke.1111000
 - 1.33.3-gke.1392000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

#### (2025-R36) Version updates

- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1011000
 - 1.31.11-gke.1064000
 - 1.31.11-gke.1135000
 - 1.32.7-gke.1016000
 - 1.32.8-gke.1005000
 - 1.33.3-gke.1392000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.

#### (2025-R36) Version updates

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
- The following versions are no longer available in the Regular channel:
 - 1.30.12-gke.1414000
 - 1.31.11-gke.1064000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

#### (2025-R36) Version updates

- The following versions are now available in the Stable channel:
 - [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012)
 - [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1372000
 - 1.31.10-gke.1067000
 - 1.32.6-gke.1096000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.12-gke.1390000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.31.11-gke.1002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.12-gke.1390000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.31.11-gke.1002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.

#### (2025-R36) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Rapid channel:
 - 1.30.14-gke.1011000
 - 1.31.11-gke.1064000
 - 1.31.11-gke.1135000
 - 1.32.7-gke.1016000
 - 1.32.8-gke.1005000
 - 1.33.3-gke.1392000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.

### Regular channel

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation in the Regular channel.
- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
- The following versions are no longer available in the Regular channel:
 - 1.30.12-gke.1414000
 - 1.31.11-gke.1064000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

### Stable channel

- The following versions are now available in the Stable channel:
 - [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012)
 - [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1372000
 - 1.31.10-gke.1067000
 - 1.32.6-gke.1096000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.12-gke.1390000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.31.11-gke.1002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.12-gke.1390000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.31.11-gke.1002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.

### Extended channel

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation in the Extended channel.
- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2547000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1756000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1101000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1079000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2507000
 - 1.28.15-gke.2564000
 - 1.29.15-gke.1686000
 - 1.29.15-gke.1773000
 - 1.30.12-gke.1414000
 - 1.31.11-gke.1064000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2527000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2527000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1713000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

### No channel

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation.
- The following versions are now available:
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2599000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1820000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.12-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1108000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.4-gke.1134000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1372000
 - 1.31.10-gke.1067000
 - 1.31.11-gke.1064000
 - 1.31.11-gke.1135000
 - 1.32.6-gke.1096000
 - 1.32.8-gke.1005000
 - 1.33.2-gke.1111000
 - 1.33.3-gke.1392000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

**Google SecOps**

Google SecOps has updated the list of supported default parsers. Parsers are updated gradually, so it might take one to four days before you see the changes reflected in your region.

The following supported default parsers have been updated. Each parser is listed by product name and `log_type` value, where applicable. This list includes both released default parsers and pending parser updates.

- A10 Load Balancer ( `A10_LOAD_BALANCER`)
- AIX system ( `AIX_SYSTEM`)
- Apache ( `APACHE`)
- Arcsight CEF ( `ARCSIGHT_CEF`)
- Aruba Switch ( `ARUBA_SWITCH`)
- Aruba ( `ARUBA_WIRELESS`)
- Attivo Networks ( `ATTIVO`)
- Auth0 ( `AUTH_ZERO`)
- Amazon VPC Transit Gateway Flow Logs ( `AWS_VPC_TRANSIT_GATEWAY`)
- AWS WAF ( `AWS_WAF`)
- Azure AD ( `AZURE_AD`)
- Azure AD Organizational Context ( `AZURE_AD_CONTEXT`)
- Azure Firewall ( `AZURE_FIREWALL`)
- Azure Front Door ( `AZURE_FRONT_DOOR`)
- Carbon Black App Control ( `CB_APP_CONTROL`)
- None ( `CHROME_MANAGEMENT`)
- Cisco ASA ( `CISCO_ASA_FIREWALL`)
- Cisco DNA Center Platform ( `CISCO_DNAC`)
- Cisco Email Security ( `CISCO_EMAIL_SECURITY`)
- Cisco Firepower NGFW ( `CISCO_FIREPOWER_FIREWALL`)
- Cisco Internetwork Operating System ( `CISCO_IOS`)
- Cisco IronPort ( `CISCO_IRONPORT`)
- Cisco ISE ( `CISCO_ISE`)
- Cisco Router ( `CISCO_ROUTER`)
- Cisco vManage SD-WAN ( `CISCO_SDWAN`)
- Cisco Switch ( `CISCO_SWITCH`)
- Cisco Umbrella Audit ( `CISCO_UMBRELLA_AUDIT`)
- Cisco VCS Expressway ( `CISCO_VCS`)
- Cisco WSA ( `CISCO_WSA`)
- Citrix Netscaler ( `CITRIX_NETSCALER`)
- Claroty Xdome ( `CLAROTY_XDOME`)
- HP Aruba (ClearPass) ( `CLEARPASS`)
- Cloudflare ( `CLOUDFLARE`)
- Cloudflare WAF ( `CLOUDFLARE_WAF`)
- Corelight ( `CORELIGHT`)
- Palo Alto Cortex XDR Alerts ( `CORTEX_XDR`)
- CrowdStrike Alerts API ( `CS_ALERTS`)
- CrowdStrike Detection Monitoring ( `CS_DETECTS`)
- CrowdStrike Falcon ( `CS_EDR`)
- CrowdStrike Falcon Stream ( `CS_STREAM`)
- Cyberark Privilege Cloud ( `CYBERARK_PRIVILEGE_CLOUD`)
- Darktrace ( `DARKTRACE`)
- Datadog ( `DATADOG`)
- Elastic Defend ( `ELASTIC_DEFEND`)
- F5 ASM ( `F5_ASM`)
- F5 Distributed Cloud Services ( `F5_DCS`)
- F5 Silverline ( `F5_SILVERLINE`)
- Fidelis Network ( `FIDELIS_NETWORK`)
- FireEye ( `FIREEYE_ALERT`)
- FireEye NX ( `FIREEYE_NX`)
- Forcepoint DLP ( `FORCEPOINT_DLP`)
- ForgeRock Identity Cloud ( `FORGEROCK_IDENTITY_CLOUD`)
- FortiGate ( `FORTINET_FIREWALL`)
- Cloud SQL ( `GCP_CLOUDSQL`)
- Google Cloud DNS Threat Detector ( `GCP_DNS_ATD`)
- Cloud Load Balancing ( `GCP_LOADBALANCING`)
- None ( `GCP_SECURITYCENTER_THREAT`)
- VPC Flow Logs ( `GCP_VPC_FLOW`)
- AWS GuardDuty ( `GUARDDUTY`)
- IBM-i Operating System ( `IBM_I`)
- Imperva ( `IMPERVA_WAF`)
- Infoblox DHCP ( `INFOBLOX_DHCP`)
- Jamf Protect Telemetry V2 ( `JAMF_TELEMETRY_V2`)
- Kemp Load Balancer ( `KEMP_LOADBALANCER`)
- Kubernetes Node ( `KUBERNETES_NODE`)
- ManageEngine AD360 ( `MANAGE_ENGINE_AD360`)
- McAfee ePolicy Orchestrator ( `MCAFEE_EPO`)
- McAfee IPS ( `MCAFEE_IPS`)
- Medigate IoT ( `MEDIGATE_IOT`)
- Microsoft Defender for Endpoint ( `MICROSOFT_DEFENDER_ENDPOINT`)
- Microsoft Graph API Alerts ( `MICROSOFT_GRAPH_ALERT`)
- Microsoft Sentinel ( `MICROSOFT_SENTINEL`)
- Microsoft SQL Server ( `MICROSOFT_SQL`)
- Mikrotik Router ( `MIKROTIK_ROUTER`)
- Netskope V2 ( `NETSKOPE_ALERT_V2`)
- Netskope Web Proxy ( `NETSKOPE_WEBPROXY`)
- Unix system ( `NIX_SYSTEM`)
- Oracle Cloud Infrastructure VCN Flow Logs ( `OCI_FLOW`)
- Office 365 ( `OFFICE_365`)
- Office 365 Message Trace ( `OFFICE_365_MESSAGETRACE`)
- Okta ( `OKTA`)
- Okta Scaleft ( `OKTA_SCALEFT`)
- Oracle ( `ORACLE_DB`)
- Orca Cloud Security Platform ( `ORCA`)
- Proofpoint Threat Response ( `PROOFPOINT_TRAP`)
- Quest Active Directory ( `QUEST_AD`)
- Radware Web Application Firewall ( `RADWARE_FIREWALL`)
- Red Hat OpenShift ( `REDHAT_OPENSHIFT`)
- Symantec Endpoint Protection ( `SEP`)
- Silverfort Authentication Platform ( `SILVERFORT`)
- Squid Web Proxy ( `SQUID_WEBPROXY`)
- STIX Threat Intelligence ( `STIX`)
- Symantec DLP ( `SYMANTEC_DLP`)
- Sysdig ( `SYSDIG`)
- Tenable Security Center ( `TENABLE_SC`)
- Trend Micro ( `TIPPING_POINT`)
- Trellix HX Event Streamer ( `TRELLIX_HX_ES`)
- Trend Micro Apex one ( `TRENDMICRO_APEX_ONE`)
- Trend Micro Vision One Activity ( `TRENDMICRO_VISION_ONE_ACTIVITY`)
- Trend Micro Vision One ( `TRENDMICRO_VISION_ONE`)
- Trend Micro Vision One Workbench ( `TRENDMICRO_VISION_ONE_WORKBENCH`)
- Ubiquiti UniFi Switch ( `UBIQUITI_SWITCH`)
- Cisco Umbrella DNS ( `UMBRELLA_DNS`)
- Cisco Umbrella IP ( `UMBRELLA_IP`)
- Varonis ( `VARONIS`)
- Vectra XDR ( `VECTRA_XDR`)
- VMware vCenter ( `VMWARE_VCENTER`)
- VMware vRealize Suite (VMware Aria) ( `VMWARE_VREALIZE`)
- Windows Event ( `WINEVTLOG`)
- Windows Event (XML) ( `WINEVTLOG_XML`)
- Zscaler CASB ( `ZSCALER_CASB`)
- ZScaler Deception ( `ZSCALER_DECEPTION`)
- Zscaler DLP ( `ZSCALER_DLP`)
- ZScaler DNS ( `ZSCALER_DNS`)
- ZScaler NGFW ( `ZSCALER_FIREWALL`)
- Zscaler Internet Access Audit Logs ( `ZSCALER_INTERNET_ACCESS`)
- Zscaler Tunnel ( `ZSCALER_TUNNEL`)
- Zscaler ( `ZSCALER_WEBPROXY`)
- Zscaler Secure Private Access Audit Logs ( `ZSCALER_ZPA_AUDIT`)
- Zscaler Private Access ( `ZSCALER_ZPA`)

The following log types were added without a default parser. Each parser is listed by product name and `log_type` value, where applicable.

- Alicloud ApsaraDB ( `ALICLOUD_APSARADB`)
- AliCloud Firewall ( `ALICLOUD_FIREWALL`)
- AuthMind ( `AUTHMIND`)
- Microsoft Entra Recommendations ( `MS_ENTRA_RECOMMENDATIONS`)
- Palo Alto Networks Prisma Access ( `PAN_PRISMA_ACCESS`)
- Trellix Malware Analysis ( `TRELLIX_AX`)
- Everfox ULTRA ( `ULTRA`)
- ZScaler NSS VM ( `ZSCALER_NSS_VM`)

**Google SecOps Marketplace**

**Google Workspace**: Version 20.0

- The following new actions have been added:

 - **Block Extension**

 - **Delete Extension**

 - **Get Extension Details**

 - **Get Host Browser Details**

 - **Search User Activity Events**

**Google Threat Intelligence**: Version 3.0

- **Integration:** Updated authentication flow.

**Google SecOps SIEM**

**Google Workspace**: Version 20.0

- The following new actions have been added:

 - **Block Extension**

 - **Delete Extension**

 - **Get Extension Details**

 - **Get Host Browser Details**

 - **Search User Activity Events**

Google SecOps has updated the list of supported default parsers. Parsers are updated gradually, so it might take one to four days before you see the changes reflected in your region.

The following supported default parsers have been updated. Each parser is listed by product name and `log_type` value, where applicable. This list includes both released default parsers and pending parser updates.

- A10 Load Balancer ( `A10_LOAD_BALANCER`)
- AIX system ( `AIX_SYSTEM`)
- Apache ( `APACHE`)
- Arcsight CEF ( `ARCSIGHT_CEF`)
- Aruba Switch ( `ARUBA_SWITCH`)
- Aruba ( `ARUBA_WIRELESS`)
- Attivo Networks ( `ATTIVO`)
- Auth0 ( `AUTH_ZERO`)
- Amazon VPC Transit Gateway Flow Logs ( `AWS_VPC_TRANSIT_GATEWAY`)
- AWS WAF ( `AWS_WAF`)
- Azure AD ( `AZURE_AD`)
- Azure AD Organizational Context ( `AZURE_AD_CONTEXT`)
- Azure Firewall ( `AZURE_FIREWALL`)
- Azure Front Door ( `AZURE_FRONT_DOOR`)
- Carbon Black App Control ( `CB_APP_CONTROL`)
- None ( `CHROME_MANAGEMENT`)
- Cisco ASA ( `CISCO_ASA_FIREWALL`)
- Cisco DNA Center Platform ( `CISCO_DNAC`)
- Cisco Email Security ( `CISCO_EMAIL_SECURITY`)
- Cisco Firepower NGFW ( `CISCO_FIREPOWER_FIREWALL`)
- Cisco Internetwork Operating System ( `CISCO_IOS`)
- Cisco IronPort ( `CISCO_IRONPORT`)
- Cisco ISE ( `CISCO_ISE`)
- Cisco Router ( `CISCO_ROUTER`)
- Cisco vManage SD-WAN ( `CISCO_SDWAN`)
- Cisco Switch ( `CISCO_SWITCH`)
- Cisco Umbrella Audit ( `CISCO_UMBRELLA_AUDIT`)
- Cisco VCS Expressway ( `CISCO_VCS`)
- Cisco WSA ( `CISCO_WSA`)
- Citrix Netscaler ( `CITRIX_NETSCALER`)
- Claroty Xdome ( `CLAROTY_XDOME`)
- HP Aruba (ClearPass) ( `CLEARPASS`)
- Cloudflare ( `CLOUDFLARE`)
- Cloudflare WAF ( `CLOUDFLARE_WAF`)
- Corelight ( `CORELIGHT`)
- Palo Alto Cortex XDR Alerts ( `CORTEX_XDR`)
- CrowdStrike Alerts API ( `CS_ALERTS`)
- CrowdStrike Detection Monitoring ( `CS_DETECTS`)
- CrowdStrike Falcon ( `CS_EDR`)
- CrowdStrike Falcon Stream ( `CS_STREAM`)
- Cyberark Privilege Cloud ( `CYBERARK_PRIVILEGE_CLOUD`)
- Darktrace ( `DARKTRACE`)
- Datadog ( `DATADOG`)
- Elastic Defend ( `ELASTIC_DEFEND`)
- F5 ASM ( `F5_ASM`)
- F5 Distributed Cloud Services ( `F5_DCS`)
- F5 Silverline ( `F5_SILVERLINE`)
- Fidelis Network ( `FIDELIS_NETWORK`)
- FireEye ( `FIREEYE_ALERT`)
- FireEye NX ( `FIREEYE_NX`)
- Forcepoint DLP ( `FORCEPOINT_DLP`)
- ForgeRock Identity Cloud ( `FORGEROCK_IDENTITY_CLOUD`)
- FortiGate ( `FORTINET_FIREWALL`)
- Cloud SQL ( `GCP_CLOUDSQL`)
- Google Cloud DNS Threat Detector ( `GCP_DNS_ATD`)
- Cloud Load Balancing ( `GCP_LOADBALANCING`)
- None ( `GCP_SECURITYCENTER_THREAT`)
- VPC Flow Logs ( `GCP_VPC_FLOW`)
- AWS GuardDuty ( `GUARDDUTY`)
- IBM-i Operating System ( `IBM_I`)
- Imperva ( `IMPERVA_WAF`)
- Infoblox DHCP ( `INFOBLOX_DHCP`)
- Jamf Protect Telemetry V2 ( `JAMF_TELEMETRY_V2`)
- Kemp Load Balancer ( `KEMP_LOADBALANCER`)
- Kubernetes Node ( `KUBERNETES_NODE`)
- ManageEngine AD360 ( `MANAGE_ENGINE_AD360`)
- McAfee ePolicy Orchestrator ( `MCAFEE_EPO`)
- McAfee IPS ( `MCAFEE_IPS`)
- Medigate IoT ( `MEDIGATE_IOT`)
- Microsoft Defender for Endpoint ( `MICROSOFT_DEFENDER_ENDPOINT`)
- Microsoft Graph API Alerts ( `MICROSOFT_GRAPH_ALERT`)
- Microsoft Sentinel ( `MICROSOFT_SENTINEL`)
- Microsoft SQL Server ( `MICROSOFT_SQL`)
- Mikrotik Router ( `MIKROTIK_ROUTER`)
- Netskope V2 ( `NETSKOPE_ALERT_V2`)
- Netskope Web Proxy ( `NETSKOPE_WEBPROXY`)
- Unix system ( `NIX_SYSTEM`)
- Oracle Cloud Infrastructure VCN Flow Logs ( `OCI_FLOW`)
- Office 365 ( `OFFICE_365`)
- Office 365 Message Trace ( `OFFICE_365_MESSAGETRACE`)
- Okta ( `OKTA`)
- Okta Scaleft ( `OKTA_SCALEFT`)
- Oracle ( `ORACLE_DB`)
- Orca Cloud Security Platform ( `ORCA`)
- Proofpoint Threat Response ( `PROOFPOINT_TRAP`)
- Quest Active Directory ( `QUEST_AD`)
- Radware Web Application Firewall ( `RADWARE_FIREWALL`)
- Red Hat OpenShift ( `REDHAT_OPENSHIFT`)
- Symantec Endpoint Protection ( `SEP`)
- Silverfort Authentication Platform ( `SILVERFORT`)
- Squid Web Proxy ( `SQUID_WEBPROXY`)
- STIX Threat Intelligence ( `STIX`)
- Symantec DLP ( `SYMANTEC_DLP`)
- Sysdig ( `SYSDIG`)
- Tenable Security Center ( `TENABLE_SC`)
- Trend Micro ( `TIPPING_POINT`)
- Trellix HX Event Streamer ( `TRELLIX_HX_ES`)
- Trend Micro Apex one ( `TRENDMICRO_APEX_ONE`)
- Trend Micro Vision One Activity ( `TRENDMICRO_VISION_ONE_ACTIVITY`)
- Trend Micro Vision One ( `TRENDMICRO_VISION_ONE`)
- Trend Micro Vision One Workbench ( `TRENDMICRO_VISION_ONE_WORKBENCH`)
- Ubiquiti UniFi Switch ( `UBIQUITI_SWITCH`)
- Cisco Umbrella DNS ( `UMBRELLA_DNS`)
- Cisco Umbrella IP ( `UMBRELLA_IP`)
- Varonis ( `VARONIS`)
- Vectra XDR ( `VECTRA_XDR`)
- VMware vCenter ( `VMWARE_VCENTER`)
- VMware vRealize Suite (VMware Aria) ( `VMWARE_VREALIZE`)
- Windows Event ( `WINEVTLOG`)
- Windows Event (XML) ( `WINEVTLOG_XML`)
- Zscaler CASB ( `ZSCALER_CASB`)
- ZScaler Deception ( `ZSCALER_DECEPTION`)
- Zscaler DLP ( `ZSCALER_DLP`)
- ZScaler DNS ( `ZSCALER_DNS`)
- ZScaler NGFW ( `ZSCALER_FIREWALL`)
- Zscaler Internet Access Audit Logs ( `ZSCALER_INTERNET_ACCESS`)
- Zscaler Tunnel ( `ZSCALER_TUNNEL`)
- Zscaler ( `ZSCALER_WEBPROXY`)
- Zscaler Secure Private Access Audit Logs ( `ZSCALER_ZPA_AUDIT`)
- Zscaler Private Access ( `ZSCALER_ZPA`)

The following log types were added without a default parser. Each parser is listed by product name and `log_type` value, where applicable.

- Alicloud ApsaraDB ( `ALICLOUD_APSARADB`)
- AliCloud Firewall ( `ALICLOUD_FIREWALL`)
- AuthMind ( `AUTHMIND`)
- Microsoft Entra Recommendations ( `MS_ENTRA_RECOMMENDATIONS`)
- Palo Alto Networks Prisma Access ( `PAN_PRISMA_ACCESS`)
- Trellix Malware Analysis ( `TRELLIX_AX`)
- Everfox ULTRA ( `ULTRA`)
- ZScaler NSS VM ( `ZSCALER_NSS_VM`)

Google SecOps has updated the list of supported default parsers. Parsers are updated gradually, so it might take one to four days before you see the changes reflected in your region.

The following supported default parsers have been updated. Each parser is listed by product name and `log_type` value, where applicable. This list includes both released default parsers and pending parser updates.

- A10 Load Balancer ( `A10_LOAD_BALANCER`)
- AIX system ( `AIX_SYSTEM`)
- Apache ( `APACHE`)
- Arcsight CEF ( `ARCSIGHT_CEF`)
- Aruba Switch ( `ARUBA_SWITCH`)
- Aruba ( `ARUBA_WIRELESS`)
- Attivo Networks ( `ATTIVO`)
- Auth0 ( `AUTH_ZERO`)
- Amazon VPC Transit Gateway Flow Logs ( `AWS_VPC_TRANSIT_GATEWAY`)
- AWS WAF ( `AWS_WAF`)
- Azure AD ( `AZURE_AD`)
- Azure AD Organizational Context ( `AZURE_AD_CONTEXT`)
- Azure Firewall ( `AZURE_FIREWALL`)
- Azure Front Door ( `AZURE_FRONT_DOOR`)
- Carbon Black App Control ( `CB_APP_CONTROL`)
- None ( `CHROME_MANAGEMENT`)
- Cisco ASA ( `CISCO_ASA_FIREWALL`)
- Cisco DNA Center Platform ( `CISCO_DNAC`)
- Cisco Email Security ( `CISCO_EMAIL_SECURITY`)
- Cisco Firepower NGFW ( `CISCO_FIREPOWER_FIREWALL`)
- Cisco Internetwork Operating System ( `CISCO_IOS`)
- Cisco IronPort ( `CISCO_IRONPORT`)
- Cisco ISE ( `CISCO_ISE`)
- Cisco Router ( `CISCO_ROUTER`)
- Cisco vManage SD-WAN ( `CISCO_SDWAN`)
- Cisco Switch ( `CISCO_SWITCH`)
- Cisco Umbrella Audit ( `CISCO_UMBRELLA_AUDIT`)
- Cisco VCS Expressway ( `CISCO_VCS`)
- Cisco WSA ( `CISCO_WSA`)
- Citrix Netscaler ( `CITRIX_NETSCALER`)
- Claroty Xdome ( `CLAROTY_XDOME`)
- HP Aruba (ClearPass) ( `CLEARPASS`)
- Cloudflare ( `CLOUDFLARE`)
- Cloudflare WAF ( `CLOUDFLARE_WAF`)
- Corelight ( `CORELIGHT`)
- Palo Alto Cortex XDR Alerts ( `CORTEX_XDR`)
- CrowdStrike Alerts API ( `CS_ALERTS`)
- CrowdStrike Detection Monitoring ( `CS_DETECTS`)
- CrowdStrike Falcon ( `CS_EDR`)
- CrowdStrike Falcon Stream ( `CS_STREAM`)
- Cyberark Privilege Cloud ( `CYBERARK_PRIVILEGE_CLOUD`)
- Darktrace ( `DARKTRACE`)
- Datadog ( `DATADOG`)
- Elastic Defend ( `ELASTIC_DEFEND`)
- F5 ASM ( `F5_ASM`)
- F5 Distributed Cloud Services ( `F5_DCS`)
- F5 Silverline ( `F5_SILVERLINE`)
- Fidelis Network ( `FIDELIS_NETWORK`)
- FireEye ( `FIREEYE_ALERT`)
- FireEye NX ( `FIREEYE_NX`)
- Forcepoint DLP ( `FORCEPOINT_DLP`)
- ForgeRock Identity Cloud ( `FORGEROCK_IDENTITY_CLOUD`)
- FortiGate ( `FORTINET_FIREWALL`)
- Cloud SQL ( `GCP_CLOUDSQL`)
- Google Cloud DNS Threat Detector ( `GCP_DNS_ATD`)
- Cloud Load Balancing ( `GCP_LOADBALANCING`)
- None ( `GCP_SECURITYCENTER_THREAT`)
- VPC Flow Logs ( `GCP_VPC_FLOW`)
- AWS GuardDuty ( `GUARDDUTY`)
- IBM-i Operating System ( `IBM_I`)
- Imperva ( `IMPERVA_WAF`)
- Infoblox DHCP ( `INFOBLOX_DHCP`)
- Jamf Protect Telemetry V2 ( `JAMF_TELEMETRY_V2`)
- Kemp Load Balancer ( `KEMP_LOADBALANCER`)
- Kubernetes Node ( `KUBERNETES_NODE`)
- ManageEngine AD360 ( `MANAGE_ENGINE_AD360`)
- McAfee ePolicy Orchestrator ( `MCAFEE_EPO`)
- McAfee IPS ( `MCAFEE_IPS`)
- Medigate IoT ( `MEDIGATE_IOT`)
- Microsoft Defender for Endpoint ( `MICROSOFT_DEFENDER_ENDPOINT`)
- Microsoft Graph API Alerts ( `MICROSOFT_GRAPH_ALERT`)
- Microsoft Sentinel ( `MICROSOFT_SENTINEL`)
- Microsoft SQL Server ( `MICROSOFT_SQL`)
- Mikrotik Router ( `MIKROTIK_ROUTER`)
- Netskope V2 ( `NETSKOPE_ALERT_V2`)
- Netskope Web Proxy ( `NETSKOPE_WEBPROXY`)
- Unix system ( `NIX_SYSTEM`)
- Oracle Cloud Infrastructure VCN Flow Logs ( `OCI_FLOW`)
- Office 365 ( `OFFICE_365`)
- Office 365 Message Trace ( `OFFICE_365_MESSAGETRACE`)
- Okta ( `OKTA`)
- Okta Scaleft ( `OKTA_SCALEFT`)
- Oracle ( `ORACLE_DB`)
- Orca Cloud Security Platform ( `ORCA`)
- Proofpoint Threat Response ( `PROOFPOINT_TRAP`)
- Quest Active Directory ( `QUEST_AD`)
- Radware Web Application Firewall ( `RADWARE_FIREWALL`)
- Red Hat OpenShift ( `REDHAT_OPENSHIFT`)
- Symantec Endpoint Protection ( `SEP`)
- Silverfort Authentication Platform ( `SILVERFORT`)
- Squid Web Proxy ( `SQUID_WEBPROXY`)
- STIX Threat Intelligence ( `STIX`)
- Symantec DLP ( `SYMANTEC_DLP`)
- Sysdig ( `SYSDIG`)
- Tenable Security Center ( `TENABLE_SC`)
- Trend Micro ( `TIPPING_POINT`)
- Trellix HX Event Streamer ( `TRELLIX_HX_ES`)
- Trend Micro Apex one ( `TRENDMICRO_APEX_ONE`)
- Trend Micro Vision One Activity ( `TRENDMICRO_VISION_ONE_ACTIVITY`)
- Trend Micro Vision One ( `TRENDMICRO_VISION_ONE`)
- Trend Micro Vision One Workbench ( `TRENDMICRO_VISION_ONE_WORKBENCH`)
- Ubiquiti UniFi Switch ( `UBIQUITI_SWITCH`)
- Cisco Umbrella DNS ( `UMBRELLA_DNS`)
- Cisco Umbrella IP ( `UMBRELLA_IP`)
- Varonis ( `VARONIS`)
- Vectra XDR ( `VECTRA_XDR`)
- VMware vCenter ( `VMWARE_VCENTER`)
- VMware vRealize Suite (VMware Aria) ( `VMWARE_VREALIZE`)
- Windows Event ( `WINEVTLOG`)
- Windows Event (XML) ( `WINEVTLOG_XML`)
- Zscaler CASB ( `ZSCALER_CASB`)
- ZScaler Deception ( `ZSCALER_DECEPTION`)
- Zscaler DLP ( `ZSCALER_DLP`)
- ZScaler DNS ( `ZSCALER_DNS`)
- ZScaler NGFW ( `ZSCALER_FIREWALL`)
- Zscaler Internet Access Audit Logs ( `ZSCALER_INTERNET_ACCESS`)
- Zscaler Tunnel ( `ZSCALER_TUNNEL`)
- Zscaler ( `ZSCALER_WEBPROXY`)
- Zscaler Secure Private Access Audit Logs ( `ZSCALER_ZPA_AUDIT`)
- Zscaler Private Access ( `ZSCALER_ZPA`)

The following log types were added without a default parser. Each parser is listed by product name and `log_type` value, where applicable.

- Alicloud ApsaraDB ( `ALICLOUD_APSARADB`)
- AliCloud Firewall ( `ALICLOUD_FIREWALL`)
- AuthMind ( `AUTHMIND`)
- Microsoft Entra Recommendations ( `MS_ENTRA_RECOMMENDATIONS`)
- Palo Alto Networks Prisma Access ( `PAN_PRISMA_ACCESS`)
- Trellix Malware Analysis ( `TRELLIX_AX`)
- Everfox ULTRA ( `ULTRA`)
- ZScaler NSS VM ( `ZSCALER_NSS_VM`)

**Google Threat Intelligence**: Version 3.0

- **Integration:** Updated authentication flow.

**Google SecOps SOAR**

**Google Workspace**: Version 20.0

- The following new actions have been added:

 - **Block Extension**

 - **Delete Extension**

 - **Get Extension Details**

 - **Get Host Browser Details**

 - **Search User Activity Events**

**Google Threat Intelligence**: Version 3.0

- **Integration:** Updated authentication flow.

**Memorystore for Valkey**

You can now use Memorystore for Valkey, along with Spring Boot and PostgreSQL, to create a session management system, scalable leaderboard system, and high-performance caching service. For more information, see [Client library code samples](https://cloud.google.com/memorystore/docs/valkey/client-library-code-samples#systems-and-services). These code samples are [Generally Available](https://cloud.google.com/products#product-launch-stages).

**SAP on Google Cloud**

**New SAP certifications: Additional M4 memory-optimized machine types**

For use with SAP HANA scale-up (OLAP and OLTP) and SAP NetWeaver workloads, SAP has certified the `m4-hypermem` Compute Engine memory-optimized machine types with 16, 32, and 64 vCPUs.

For more information, see:

- [M4 memory-optimized machine types for SAP HANA](https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#m4-memory-optimized)
- [Certified machine types for SAP applications](https://docs.cloud.google.com/sap/docs/certifications-sap-apps#sap-certified-vms)

**Security Command Center**

Compliance Manager (available in
[Preview](https://cloud.google.com/products#product-launch-stages)) now lets you
[remove resources from deployed frameworks](https://docs.cloud.google.com/security-command-center/docs/compliance-manager-apply-framework#remove-resource-assignments).

**Text-to-Speech**

Chirp 3: HD voices is available on the `europe-west2` endpoint. For more information, see [Chirp 3: HD voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd).

Chirp 3: instant custom voice supports the Chirp 3: HD voice controls for pace control, pause control, and custom pronunciations. For more information, see the [Chirp 3: instant custom voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice#use_chirp_3_hd_voice_controls) page.

## August 26, 2025

**Apigee UI**

On August 26, 2025, we released an updated version of the Apigee UI.

**Debug view settings are now retained when switching between transactions**

When switching between transactions in the debug view the following view settings are now retained:

- The state of the expand all toggle
- The zoom level of the graph
- The positioning of the viewport in the graph (best effort). This may be modified due to discrepancies in between the transactions
- The search filter. The active match will go into an indeterminate when switching transactions.

**Added Display name column to Apps table**

Added a column to the [Apps table](https://docs.cloud.google.com/apigee/docs/api-platform/publish/creating-apps-surface-your-api#register) to show the App display name separate from the App name. The **App name** column will no longer show the display name if one is set. Instead the display name will appear in the new **Display name** column. You can also now filter by the **App name** and **Display name** independently.

**BigQuery**

You can [deduplicate table data](https://docs.cloud.google.com/bigquery/docs/data-prep-get-suggestions#deduplicate) with Gemini assistance in your [BigQuery data preparations](https://docs.cloud.google.com/bigquery/docs/data-prep-introduction). Deduplication is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Cloud DNS**

DNS64 is available in [GA](https://cloud.google.com/products#product-launch-stages).

DNS64 provides synthesized IPv6 addresses for IPv4 destinations. For more information, see the following:

- [DNS64 overview](https://cloud.google.com/dns/docs/overview#dns64-overview)
- [Configure DNS64 server policies](https://cloud.google.com/dns/docs/configure-dns64)

**Cloud Healthcare API**

**Preview:** Cloud Healthcare API has launched DICOM Updates and Patches. This
allows customers to update their DICOM data in-place. For more information, see
[Update and patch DICOM studies, series, and instances](https://cloud.google.com/healthcare-api/docs/how-tos/dicom-update-patch).

**Cloud Load Balancing**

The internal and external passthrough Network Load Balancers now support load balancing to unmanaged instance groups comprised of IPv6-only VM instances.

Protocol forwarding also supports IPv6-only target instances.

For more details, see the following pages:

- [Protocol forwarding overview](https://cloud.google.com/load-balancing/docs/protocol-forwarding)
- [Backend service-based external passthrough Network Load Balancer overview](https://cloud.google.com/load-balancing/docs/network/networklb-backend-service)
- [Internal passthrough Network Load Balancer overview](https://cloud.google.com/load-balancing/docs/internal)
- [Set up an internal passthrough Network Load Balancer with IPv6-only subnets and backends](https://cloud.google.com/load-balancing/docs/internal/setting-up-internal#configure-ipv6-only)

This feature is available in **General Availability**.

**Cloud NAT**

Cloud NAT gateways for Public NAT support IPv6 to IPv4 network address translation in **General Availability**. For more information, see [NAT64 in Public NAT](https://cloud.google.com/nat/docs/public-nat#nat64).

**Cluster Toolkit**

Cluster Toolkit version v1.63.0 is available. This release upgrades Slurm image versions to the `6-11` iteration, such as
`slurm-gcp-6-11-hpc-rocky-linux-8`. This version transitions the Dynamic
Workload Scheduler (DWS) Flex-start to regional managed instance
groups (MIGs). This version also includes breaking changes, such as updating the
file storage for A3 Ultra machine types to basic HDD. For a comprehensive list
of all new features, improvements, and bug fixes, please see the [release\
announcement on\
GitHub](https://github.com/GoogleCloudPlatform/cluster-toolkit/discussions/4570).

**Compute Engine**

**Generally available**: You can create instances that use only IPv6 IP addresses. For more information, see [Create an IPv6-only instance](https://docs.cloud.google.com/compute/docs/instances/create-ipv6-instance#create-vm-ipv6-only).

**Dataflow**

Dataflow [Runner v2](https://cloud.google.com/dataflow/docs/runner-v2) fixes an issue that could cause data discrepancies when using splittable DoFns, particularly when processing large datasets as side inputs. This fix ensures that all data is accurately processed and transmitted within the pipeline. This improvement is available in recent Dataflow service releases, and is automatically enabled when using Dataflow Runner v2.

**Note:** After this fix, pipelines that previously experienced data loss due to this issue might consume more resources (such as CPU, memory, and processing time) because more data is being processed. This increase in resource usage is expected and reflects the correct behavior of the pipeline.

**Generative AI on Vertex AI**

**Gemini 2.5 Flash Image Preview**

[Gemini 2.5 Flash Image](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash#image-generation) ( `gemini-2.5-flash-image-preview`) is available in [Preview](https://cloud.google.com/products#product-launch-stages). Gemini 2.5 Flash Image Preview supports additional image generation and editing features such as [image generation from multiple reference images](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-generation#image-generation) and [improved multi-turn image editing](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-editing#multi-turn-editing).

**Vertex AI model tuning and Gen AI evaluation service**

Vertex AI model tuning now supports integration with the Gen AI evaluation service in Preview. You can automatically run evaluations on your tuned models and intermediate checkpoints. For more information, see [Create a tuning job](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini-use-supervised-tuning#create_a_text_model_supervised_tuning_job).

**Memorystore for Memcached**

You can now use Cloud Logging to query and view maintenance logs for a Memorystore for Memcached instance. For more information, see [View maintenance logs](https://docs.cloud.google.com/memorystore/docs/memcached/view-maintenance-logs). This feature is [Generally Available](https://cloud.google.com/products#product-launch-stages).

**Memorystore for Redis**

You can now use Cloud Logging to query and view maintenance logs for a Memorystore for Redis instance. For more information, see [View maintenance logs](https://docs.cloud.google.com/memorystore/docs/redis/view-maintenance-logs). This feature is [Generally Available](https://cloud.google.com/products#product-launch-stages).

**Memorystore for Redis Cluster**

You can now use Cloud Logging to query and view maintenance logs for a cluster in Memorystore for Redis Cluster. For more information, see [View maintenance logs](https://cloud.google.com/memorystore/docs/cluster/view-maintenance-logs). This feature is [Generally Available](https://cloud.google.com/products#product-launch-stages).

**Memorystore for Valkey**

You can now use Cloud Logging to query and view maintenance logs for a Memorystore for Valkey instance. For more information, see [View maintenance logs](https://cloud.google.com/memorystore/docs/valkey/view-maintenance-logs). This feature is [Generally Available](https://cloud.google.com/products#product-launch-stages).

**Virtual Private Cloud**

IPv6-only subnets and instances are available in **General Availability**. For more information, see the following:

- [Add an IPv6-only subnet](https://cloud.google.com/vpc/docs/create-modify-vpc-networks#add-subnet-ipv6-only)
- [Create an IPv6-only instance](https://cloud.google.com/compute/docs/instances/create-ipv6-instance#create-vm-ipv6-only)
- [Configure IPv6-only subnets and instances with DNS64 and NAT64](https://cloud.google.com/vpc/docs/connect-ipv6-to-ipv4)

You can also use an IPv6-only NAT subnet to [publish a service with Private Service Connect](https://cloud.google.com/vpc/docs/configure-private-service-connect-producer#publish-service).

For information about which services support IPv6-only configurations, see [IPv6 support in Google Cloud](https://cloud.google.com/vpc/docs/ipv6-support).

VPC Flow Logs supports logging for [RDMA flows over Converged Ethernet](https://cloud.google.com/vpc/docs/rdma-network-profiles#overview), such as GPU-to-GPU flows from A3 Ultra, A4, and A4X VMs. This feature is available in **General Availability**. For more information, see [About VPC Flow Logs records](https://cloud.google.com/vpc/docs/about-flow-logs-records).

## August 25, 2025

**Apigee Advanced API Security**

On August 25, 2025 we released an updated version of Advanced API Security

**Note:** Rollouts of this release to production instances will begin within two business days and may take four or more business days to complete across all Google Cloud zones. Your instances may not have the feature available until the rollout is complete.

**Additional details and explanations for incidents and traffic identified as anomalous in Abuse Detection Advanced Anomaly Detection**

Starting with this release, additional details are available for anomalies detected in incidents and detected traffic, including details on why traffic was flagged as anomalous, the days and times it triggered, time series charts showing anomalous traffic spikes, and direct links to the Google Cloud Logging for events.

See the [Abuse detection "Details view"](https://docs.cloud.google.com/apigee/docs/api-security/abuse-detection#details-view) for more information.

**Apigee Integrated Portal**

On August 25, 2025 we released a new version of the Apigee integrated portal.

This release includes general improvements to performance and availability.

**Apigee UI**

On August 25, 2025 we released a new version of the Apigee integrated portal.

This release includes general improvements to performance and availability.

**App Hub**

App Hub supports resources from the following sources in [Preview](https://cloud.google.com/products#product-launch-stages):

- Vertex AI
 - Pipeline job
 - Custom job
 - Hyperparameter tuning job
 - Index
 - Index endpoint
 - NAS job
 - Model deployment monitoring job
- Compute Engine
 - Autoscaler
 - Commitment
 - Disk
 - Regional disk
 - Instance template
 - Regional instance template
 - License
 - Node group
 - Image
 - Resource policy
 - Reservation
 - Node template
 - Router
 - Snapshot
 - Route
 - Subnetwork
 - Global public delegated prefix
 - Public delegated prefix
- Dataflow
 - Job
- Datastream
 - Stream
- Cloud DNS
 - Managed zone
 - Policy

**BigQuery**

You can use the [`ST_REGIONSTATS` geography function](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/geography_functions#st_regionstats) to combine raster data using Earth Engine with your vector data stored in BigQuery. For more information, see [Work with raster data](https://docs.cloud.google.com/bigquery/docs/raster-data) and try the tutorial that shows you how to [use raster data to analyze global temperature](https://docs.cloud.google.com/bigquery/docs/raster-tutorial-weather). This feature is [generally available](https://cloud.google.com/products#product-launch-stages).

You can now use data insights to have Gemini [generate table and column descriptions from table metadata](https://docs.cloud.google.com/bigquery/docs/data-insights). This feature is [generally available](https://cloud.google.com/products#product-launch-stages) (GA).

### Python

#### [3.36.0](https://github.com/googleapis/python-bigquery/compare/v3.35.1...v3.36.0) (2025-08-20)

##### Features

- Add created/started/ended properties to RowIterator. ( [#2260](https://github.com/googleapis/python-bigquery/issues/2260)) ( [0a95b24](https://github.com/googleapis/python-bigquery/commit/0a95b24192395cc3ccf801aa9bc318999873a2bf))
- Retry query jobs if `jobBackendError` or `jobInternalError` are encountered ( [#2256](https://github.com/googleapis/python-bigquery/issues/2256)) ( [3deff1d](https://github.com/googleapis/python-bigquery/commit/3deff1d963980800e8b79fa3aaf5b712d4fd5062))

##### Documentation

- Add a TROUBLESHOOTING.md file with tips for logging ( [#2262](https://github.com/googleapis/python-bigquery/issues/2262)) ( [b684832](https://github.com/googleapis/python-bigquery/commit/b68483227693ea68f6b12eacca2be1803cffb1d1))
- Update README to break infinite redirect loop ( [#2254](https://github.com/googleapis/python-bigquery/issues/2254)) ( [8f03166](https://github.com/googleapis/python-bigquery/commit/8f031666114a826da2ad965f8ecd4727466cb480))

**Bigtable**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Node.js

### Changes for [@google-cloud/bigtable](https://github.com/googleapis/nodejs-bigtable)

#### [6.4.0](https://github.com/googleapis/nodejs-bigtable/compare/v6.3.0...v6.4.0) (2025-08-21)

##### Features

- Enable csm by default ( [#1695](https://github.com/googleapis/nodejs-bigtable/issues/1695)) ( [9744aa3](https://github.com/googleapis/nodejs-bigtable/commit/9744aa355e87c2170019c52b58d1045160f19e7c))
- For application latencies timed stream a few cosmetic changes are needed ( [#1645](https://github.com/googleapis/nodejs-bigtable/issues/1645)) ( [75d1a6f](https://github.com/googleapis/nodejs-bigtable/commit/75d1a6f5bc8d8cd74214bdf3c9db9d06786f9575))

**Cloud Logging**

### Java

#### [3.23.3](https://github.com/googleapis/java-logging/compare/v3.23.2...v3.23.3) (2025-08-20)

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.0 ( [#1848](https://github.com/googleapis/java-logging/issues/1848)) ( [162ef56](https://github.com/googleapis/java-logging/commit/162ef563793270c236ecf7ca2524ad3b560d7a12))

**Cloud Monitoring**

Your Application Monitoring dashboards will display latency, error rates, and
traffic level for workloads deployed on Google Kubernetes Engine, when you
instrument your application with OpenTelemetry. To learn more, see
[Instrument an application for Application Monitoring](https://cloud.google.com/monitoring/docs/instrument-for-application-monitoring).

**Cloud Storage**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Node.js

### Changes for [@google-cloud/storage](https://github.com/googleapis/nodejs-storage)

#### [7.17.0](https://github.com/googleapis/nodejs-storage/compare/v7.16.0...v7.17.0) (2025-08-18)

##### Features

- Add CSEK to download ( [#2604](https://github.com/googleapis/nodejs-storage/issues/2604)) ( [cacc0be](https://github.com/googleapis/nodejs-storage/commit/cacc0be49a4fe81c384180bdfd77820b6b3f3001))

##### Bug Fixes

- Propagate errors when using pipelines ( [#2560](https://github.com/googleapis/nodejs-storage/issues/2560)) ( [#2624](https://github.com/googleapis/nodejs-storage/issues/2624)) ( [a43b490](https://github.com/googleapis/nodejs-storage/commit/a43b4904ecf2ebacde22bc6efbdcf97ac886e28d))
- Typo correction ( [#2610](https://github.com/googleapis/nodejs-storage/issues/2610)) ( [9cae69c](https://github.com/googleapis/nodejs-storage/commit/9cae69cc280227737b5a1a1476eae1b2612b162b))

### Go

### Changes for [storage/internal/apiv2](https://github.com/googleapis/google-cloud-go/tree/main/storage/internal/apiv2)

#### [1.56.1](https://github.com/googleapis/google-cloud-go/compare/storage/v1.56.0...storage/v1.56.1) (2025-08-19)

##### Bug Fixes

- **storage:** Fix redirect logic in MRD ( [#12733](https://github.com/googleapis/google-cloud-go/issues/12733)) ( [9f369f9](https://github.com/googleapis/google-cloud-go/commit/9f369f931853220550cabb3d67a5a5d3d9e137ba))
- **storage:** Pass all user options to NewService ( [#12615](https://github.com/googleapis/google-cloud-go/issues/12615)) ( [77cdb83](https://github.com/googleapis/google-cloud-go/commit/77cdb832a374eba29e4de7699324a87f1d20eea3))
- **storage:** ZB Reader redirect support ( [#12703](https://github.com/googleapis/google-cloud-go/issues/12703)) ( [3c7ea5c](https://github.com/googleapis/google-cloud-go/commit/3c7ea5ceb199d5787d36bf8f415f028bea66e3b5))

**Container Optimized OS**

### cos-beta-125-19216-0-24

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.41](https://cos.googlesource.com/third_party/kernel/+/02d39c3c0c9c42945d7d727b09fd66a344ac6fb8) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19216.0.24/lakitu/gpu_driver_versions.textproto) |

Added kernel support for bare-metal on the NVIDIA Grace platform.

Added TDX RTMR support.

Removed the cloud-final.service dependency on multi-user.target which could delay cloud-init user-data scripts indefinitely when long-running startup scripts are used.

Disabled DNSSEC by default for COS TPU VMs.

Added IPv6 support for machines using the IDPF driver.

Enabled the google-guest-agent's network management functionality.

Added ConnectX-8 RDMA support.

Installed app-misc/c\_rehash.

Fixed an issue where cpusets cgroups did not work with
cgroup v1 enabled.

Fixed KCTF-abad3d0 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811484 -> 811541

### cos-121-18867-199-43

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/deeeb8e797576b7e1e58e75b8b6d20d26d3ea7ab) | v27.5.1 | v2.0.6 | [See List](https://storage.googleapis.com/cos-tools/18867.199.43/lakitu/gpu_driver_versions.textproto) |

Disabled DNSSEC by default for COS TPU VMs.

Added IPv6 support for machines using the IDPF driver.

Added support for the Lustre 2.14.0\_p216 drivers.

Fixed KCTF-abad3d0 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811736 -> 811817

### cos-117-18613-339-44

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.6.97](https://cos.googlesource.com/third_party/kernel/+/dbb5daa347de068ce303416670bb9f859074ea88) | v24.0.9 | v1.7.28 | [See List](https://storage.googleapis.com/cos-tools/18613.339.44/lakitu/gpu_driver_versions.textproto) |

Disabled DNSSEC by default for COS TPU VMs.

Added IPv6 support for machines using the IDPF driver.

Added support for the Lustre 2.14.0\_p216 drivers.

Fixed KCTF-abad3d0 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811771 -> 811728

### cos-dev-129-19251-0-0

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.12.42](https://cos.googlesource.com/third_party/kernel/+/bb106cd2966ddeca447529bc878f7ec95ed4e9c2) | v27.5.1 | v2.1.3 | [See List](https://storage.googleapis.com/cos-tools/19251.0.0/lakitu/gpu_driver_versions.textproto) |

Added support for the Lustre 2.14.0\_p216 drivers.

Fixed KCTF-abad3d0 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 811494 -> 811419

### cos-113-18244-448-33

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.144](https://cos.googlesource.com/third_party/kernel/+/be0696379db5a3b49f401e243d019e6df00a0504) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/18244.448.33/lakitu/gpu_driver_versions.textproto) |

Disabled DNSSEC by default for COS TPU VMs.

Fixed KCTF-abad3d0 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812040 -> 812035

### cos-109-17800-570-37

| | | | |
| --- | --- | --- | --- |
| Kernel | Docker | Containerd | [GPU Drivers](https://cloud.google.com/container-optimized-os/docs/how-to/run-gpus) |
| [COS-6.1.143](https://cos.googlesource.com/third_party/kernel/+/69a4dc1bdd77106e675905e62d935738f80567d2) | v24.0.9 | v1.7.27 | [See List](https://storage.googleapis.com/cos-tools/17800.570.37/lakitu/gpu_driver_versions.textproto) |

Disabled DNSSEC by default for COS TPU VMs.

Fixed KCTF-abad3d0 in the Linux kernel.

Runtime sysctl changes:

- Changed: fs.file-max: 812258 -> 812214

**Firestore in Datastore mode**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-datastore](https://github.com/googleapis/java-datastore)

#### [2.31.4](https://github.com/googleapis/java-datastore/compare/v2.31.3...v2.31.4) (2025-08-22)

##### Bug Fixes

- **deps:** Update the Java code generator (gapic-generator-java) to 2.62.0 ( [90f5526](https://github.com/googleapis/java-datastore/commit/90f552624627b3ca6fde4b4241b66893019174dd))

#### [2.31.3](https://github.com/googleapis/java-datastore/compare/v2.31.2...v2.31.3) (2025-08-20)

##### Dependencies

- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.0 ( [#1944](https://github.com/googleapis/java-datastore/issues/1944)) ( [30a6e28](https://github.com/googleapis/java-datastore/commit/30a6e2856ee87568f14bbe94fe5918a4ecea4612))

**Google Cloud Architecture Center**

[Optimize AI and ML workloads with Cloud Storage FUSE](https://cloud.google.com/architecture/optimize-ai-ml-workloads-cloud-storage-fuse): Updated Anywhere Cache features for multi-regional deployments.

[Optimize AI and ML workloads with Google Cloud Managed Lustre](https://cloud.google.com/architecture/optimize-ai-ml-workloads-managed-lustre): Revised the storage capacity, scaling capacity, and performance tiers for Managed Lustre. Added link to the Managed Lustre module in the Cluster Toolkit for easy deployment.

**Google Kubernetes Engine**

In GKE version 1.33 and later, the Horizontal Pod Autoscaler
has been re-architected for improved performance and scalability. This update
enables a consistent 15-second recalculation period and supports up to 5,000 HPA
objects per cluster.

For more information see, [Horizontal Pod autoscaling](https://cloud.google.com/kubernetes-engine/docs/concepts/horizontalpodautoscaler#scalability).

**Migrate to Virtual Machines**

**Generally available:** The Basic Input/Output System (BIOS) to Unified Extensible Firmware Interface (UEFI) conversion option is now generally available. Migrate to Virtual Machines lets you convert the OS boot type of a VM instance from BIOS to UEFI. This option is useful when you want to securely boot your VM instance, as secure boot is only supported by UEFI. For more information, see the table in [Configure the target for a migrated VM](https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms#configure-target).

**NetApp Volumes**

Google Cloud NetApp Volumes now supports the external replication feature in allow-listed General Availability (GA) for Standard, Premium, and Extreme service levels. This feature uses bi-directional SnapMirror to replicate data between ONTAP-based systems and NetApp Volumes. For more information, see [About external replication](https://cloud.google.com/netapp/volumes/docs/protect-data/replicate-ontap/overview#about_external_replication).

**Network Connectivity Center**

[IPv4 and IPv6 address range filtering for VPC spokes](https://cloud.google.com/network-connectivity/docs/network-connectivity-center/how-to/working-with-hubs-spokes#update-spoke-ipv4) is available in [GA](https://cloud.google.com/products#product-launch-stages).

This feature lets you change IPv4 and IPv6 address ranges for VPC spokes that are exported to a hub.

**Pub/Sub**

A weekly digest of client library updates from across the [Cloud SDK](https://cloud.google.com/sdk).

### Java

### Changes for [google-cloud-pubsub](https://github.com/googleapis/java-pubsub)

#### [1.141.3](https://github.com/googleapis/java-pubsub/compare/v1.141.2...v1.141.3) (2025-08-19)

##### Bug Fixes

- Use the system executor instead of a separate thread pool for EOD ack/modack callbacks ( [#2526](https://github.com/googleapis/java-pubsub/issues/2526)) ( [ffeb017](https://github.com/googleapis/java-pubsub/commit/ffeb017a58ca486688105738f180d70df33a74de))

##### Dependencies

- Update actions/checkout action to v5 ( [#2520](https://github.com/googleapis/java-pubsub/issues/2520)) ( [409398a](https://github.com/googleapis/java-pubsub/commit/409398a40f71866d5a84b4542d582777ee240a08))
- Update dependency com.google.cloud:google-cloud-bigquery to v2.54.1 ( [#2523](https://github.com/googleapis/java-pubsub/issues/2523)) ( [0678a74](https://github.com/googleapis/java-pubsub/commit/0678a74dc22f73cd8ec8c4893c1a8dd60449b128))
- Update dependency com.google.cloud:google-cloud-core to v2.60.0 ( [#2527](https://github.com/googleapis/java-pubsub/issues/2527)) ( [0166e21](https://github.com/googleapis/java-pubsub/commit/0166e21012f0bc2ccb2e832d6f27e60ad3382456))
- Update dependency com.google.cloud:google-cloud-storage to v2.55.0 ( [#2517](https://github.com/googleapis/java-pubsub/issues/2517)) ( [b67acf1](https://github.com/googleapis/java-pubsub/commit/b67acf1294249be308568f49f287897ae55ced08))
- Update dependency com.google.cloud:sdk-platform-java-config to v3.52.0 ( [#2528](https://github.com/googleapis/java-pubsub/issues/2528)) ( [e424d11](https://github.com/googleapis/java-pubsub/commit/e424d11ffe0fbe242c59dec44ac1af2f9bd80173))
- Update dependency com.google.protobuf:protobuf-java-util to v4.32.0 ( [#2524](https://github.com/googleapis/java-pubsub/issues/2524)) ( [44ff087](https://github.com/googleapis/java-pubsub/commit/44ff0873171f8fe2e7cd79b4550f8ec94ea2c99a))
- Update dependency org.assertj:assertj-core to v3.27.4 ( [#2518](https://github.com/googleapis/java-pubsub/issues/2518)) ( [67695bc](https://github.com/googleapis/java-pubsub/commit/67695bc50eafc475866eb6c300b3359083ecfe00))

**Sensitive Data Protection**

The `DOCUMENT_TYPE/FINANCE/INVOICE` and `DOCUMENT_TYPE/MEDICAL/RECORD` infoType detectors are available in `global` and the `asia`, `europe`, and `us` multi-regions. For more information about all infoTypes, see [InfoType detector reference](https://cloud.google.com/sensitive-data-protection/docs/infotypes-reference).

**Spanner**

You can now terminate multiple active queries in your Spanner instance. Active queries are long-running queries that might affect the performance of your instance. Monitoring these queries can help you identify causes of instance latency and high CPU usage. Terminating queries might help free up resources and reduce the load on your instance.

For more information, see [Monitor active queries](https://cloud.google.com/spanner/docs/monitor-active-queries#terminate-query).

## August 22, 2025

**Apigee API hub**

**Deprovision API hub in the UI**

You can now deprovision an API hub instance from the **API hub > Settings > Actions** page in the Google Cloud console.

For more information, see [Deprovision Apigee API hub](https://docs.cloud.google.com/apigee/docs/apihub/deprovision).

**Create and delete custom plugins in the UI**

You can now create and delete custom plugins from the **API hub > Settings > Plugins** page in the Google Cloud console.

For more information, see [Create custom plugins](https://docs.cloud.google.com/apigee/docs/apihub/create-custom-plugins) and [Manage custom plugins](https://docs.cloud.google.com/apigee/docs/apihub/manage-custom-plugins).

**BigQuery**

Multi-statement transactions are now available for [BigLake Iceberg tables in BigQuery](https://docs.cloud.google.com/bigquery/docs/iceberg-tables#use_multi-statement_transactions). This feature is in [Preview](https://cloud.google.com/products#product-launch-stages).

**Dataproc**

New [Dataproc Serverless for Spark runtime versions](https://cloud.google.com/dataproc-serverless/docs/concepts/versions/dataproc-serverless-versions):

- 1.2.58
- 2.2.58
- 2.3.9

## August 21, 2025

**Agent Assist**

[Article suggestion](https://cloud.google.com/agent-assist/docs/article-suggestion) and [FAQ Assist](https://cloud.google.com/agent-assist/docs/faq) are no longer in use and you can't create new conversation profiles for them. These two features will be permanently removed on April 1, 2026. Refer to [Generative knowledge assist](https://cloud.google.com/agent-assist/docs/generative-knowledge-assist) for an alternative.

**Anthos Config Management**

Announcing experimental features: help shape the future of Config Sync features by providing direct feedback.

- Introducing PostSync, a feature that lets you run custom actions like cleanup scripts or notifications right after your configurations are synced. We're looking for your feedback to shape its future! Check out the [Post Sync discussion](https://github.com/GoogleContainerTools/kpt-config-sync/discussions/1830) to share your thoughts, suggestions, and bug reports before December 1, 2025.

Config Sync now supports syncing from Secure Source Manager git repositories. For more information, see [Grant access to Git](https://docs.cloud.google.com/kubernetes-engine/enterprise/config-sync/docs/how-to/installing-config-sync#git-creds-secret).

Addressed multiple Common Vulnerabilities and Exposures (CVEs) by updating dependencies.

**App Engine flexible environment Go**

Support for [Go 1.25 runtime](https://cloud.google.com/appengine/docs/flexible/go/runtime) is in [General Availability (GA)](https://cloud.google.com/products/#product-launch-stages).

**App Engine standard environment Go**

Support for [Go 1.25 runtime](https://cloud.google.com/appengine/docs/standard/go/runtime) is in [General Availability (GA)](https://cloud.google.com/products/#product-launch-stages).

**BigQuery**

Starting September 25, 2025, the BigQuery Data Transfer Service for third-party SAAS and database connectors will update to a consumption-based pricing model. With this new pricing model, you will be charged based on the compute resources consumed by your data transfers, measured in slot-hours. For more information, see [Data Transfer Service pricing](https://cloud.google.com/bigquery/pricing#section-5). This pricing update applies to the following third-party connectors when they are [generally available (GA)](https://cloud.google.com/products#product-launch-stages):

- [Facebook Ads](https://docs.cloud.google.com/bigquery/docs/facebook-ads-transfer)
- [MySQL](https://docs.cloud.google.com/bigquery/docs/mysql-transfer)
- [Oracle](https://docs.cloud.google.com/bigquery/docs/oracle-transfer)
- [PostgreSQL](https://docs.cloud.google.com/bigquery/docs/postgresql-transfer)
- [Salesforce](https://docs.cloud.google.com/bigquery/docs/salesforce-transfer)
- [Salesforce Marketing Cloud](https://docs.cloud.google.com/bigquery/docs/sfmc-transfer)
- [ServiceNow](https://docs.cloud.google.com/bigquery/docs/servicenow-transfer)
- Other third-party connectors planned for future releases

**Cloud Composer**

Improved the startup times of Airflow workers for environments that have a
large number of custom PyPI packages installed.

This feature was
[announced previously](https://cloud.google.com/composer/docs/release-notes#June_02_2025)
and has finished gradually rolling out to all regions supported by
Cloud Composer.

Airflow UI now shows the correct value of the `[core]dags_folder` Airflow
configuration option.

_(Airflow 2.10.5)_ The `apache-airflow-providers-google` package was upgraded to version 17.1.0 in Cloud Composer 2 images and Cloud Composer 3 builds.

For more information about changes, see the [apache-airflow-providers-google changelog](https://airflow.apache.org/docs/apache-airflow-providers-google/stable/changelog.html) from version 15.1.0 to version 17.1.0.

_(Airflow 2.10.5)_ The `apache-airflow-providers-cncf-kubernetes` package was [upgraded to version 10.7.0](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/changelog.html) from version 10.6.1. For changes in other packages, see the [preinstalled packages changelog](https://cloud.google.com/composer/docs/versions-packages).

New [Airflow builds](https://cloud.google.com/composer/docs/composer-versions#images-composer-3)
are available in Cloud Composer 3:

- [composer-3-airflow-2.10.5-build.12](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-10-5-build-12) (default)
- [composer-3-airflow-2.9.3-build.32](https://cloud.google.com/composer/docs/versions-packages#composer-3-airflow-2-9-3-build-32)

New [images](https://cloud.google.com/composer/docs/composer-versions#images-composer-2)
are available in Cloud Composer 2:

- [composer-2.14.0-airflow-2.10.5](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-0-airflow-2-10-5) (default)
- [composer-2.14.0-airflow-2.9.3](https://cloud.google.com/composer/docs/versions-packages#composer-2-14-0-airflow-2-9-3)

The following Cloud Composer versions and builds have reached their
[end of support period](https://cloud.google.com/composer/docs/composer-versioning-overview#version-deprecation-and-support):
composer-2.9.0, composer-2.9.1, and composer-3-airflow-2.7.3 builds from build.5 to build.14.

**Cloud Monitoring**

The following infrastructure is now integrated with Application Monitoring,
which is in public preview.

- AlloyDB for PostgreSQL clusters and services
- Bigtable clusters and services
- Dataproc Metastore services
- Cloud Deploy delivery pipelines
- Firestore databases
- Secret Manager secrets

To learn more, see
[Application Monitoring overview](https://cloud.google.com/monitoring/docs/about-application-monitoring)
and
[Supported infrastructure](https://cloud.google.com/monitoring/docs/application-monitoring-services).

**Cloud Run**

Support for [Go 1.25 runtime](https://cloud.google.com/run/docs/runtime-support#go) is in [General Availability (GA)](https://cloud.google.com/products?e=48754805&hl=en#product-launch-stages).

**Cloud Run functions**

Support for [Go 1.25 runtime](https://cloud.google.com/functions/docs/concepts/execution-environment#go) is in [General Availability (GA)](https://cloud.google.com/products/?_gl=1*dplot*_ga*MTM2MDk5MzEzMi4xNzQ1ODg0OTY5*_ga_4LYFWVHBEB*MTc0NjE0MTA3Ny4yMi4xLjE3NDYxNDEwOTYuMC4wLjA.#product-launch-stages).

**Cloud SQL for MySQL**

You can save and manage SQL queries in Cloud SQL Studio. This feature is in [Preview](https://cloud.google.com/products#product-launch-stages). For more information, see [Saved queries overview](https://cloud.google.com/sql/docs/mysql/saved-queries).

**Cloud SQL for PostgreSQL**

You can save and manage SQL queries in Cloud SQL Studio. This feature is in [Preview](https://cloud.google.com/products#product-launch-stages). For more information, see [Saved queries overview](https://cloud.google.com/sql/docs/postgres/saved-queries).

**Cloud SQL for SQL Server**

You can save and manage SQL queries in Cloud SQL Studio. This feature is in [Preview](https://cloud.google.com/products#product-launch-stages). For more information, see [Saved queries overview](https://cloud.google.com/sql/docs/sqlserver/saved-queries).

**Dataform**

A security vulnerability was discovered in the Dataform API. This vulnerability could potentially allow unauthorized access to customer code repositories and data. For more information, see
[GCP-2025-045 security bulletin](https://docs.cloud.google.com/dataform/docs/security-bulletins#gcp-2025-045).

**Dataproc**

**Serverless for Apache Spark:** Fixed a bug in Dataproc Batches that occasionally caused higher latency before an application was started.

**Gemini Enterprise**

**Full sync in SharePoint connector to avoid duplicate documents**

Because of a change that tries to optimize the sync performance, performing an incremental sync in a [SharePoint connector data store](https://cloud.google.com/agentspace/docs/connect-sharepoint-online) can cause duplicate documents for `file` entity types. This is applicable to all SharePoint connectors created before August 21, 2025, that contain `file` entity types.

As a one-time solution, you can avoid duplication by either running a full sync manually or waiting for the next scheduled full sync. After performing the full sync, you can perform incremental syncs without generating any duplicate documents.

**Generative AI on Vertex AI**

**Vertex AI Agent Engine**

Agent Engine now supports the following enterprise security features:

- You can now deploy your agents in a private VPC environment, configuring a Private Service Connect interface, to ensure data privacy and meet security and compliance requirements. For more information, see [Configure Private Service Connect interface](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i).

- You can now use your own [customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/manage/access#cmek) to protect data at rest.

- You can now specify [customized resource controls](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#customized-resource-controls), such as the minimum and maximum number of application instances, resource limits for each container, and concurrency for each container.

- As a part of Vertex AI Platform, Vertex AI Agent Engine now supports [HIPAA](https://cloud.google.com/security/compliance/hipaa) workloads.


For more information, see [Agent Engine overview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview#enterprise_security).

**Google Cloud Architecture Center**

(New guide) [Oracle PeopleSoft on Compute Engine with Oracle Exadata](https://cloud.google.com/architecture/oracle-peoplesoft-with-oci-exadata): Shows how to build the infrastructure to run Oracle PeopleSoft applications with OCI Exadata databases in Google Cloud.

**Google Kubernetes Engine**

The [M4 machine series](https://cloud.google.com/compute/docs/memory-optimized-machines#m4_series)
is generally available in GKE Autopilot clusters with
version 1.33.4-gke.1013000 or later. For more information, see M4 in
[Resource requests in Autopilot](https://cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests).

Starting with GKE version 1.33.2-gke.1240000 and later, you can
now specify the network service tier (Standard or Premium) for ephemeral IP
addresses used by the `gke-l7-regional-external-managed` GatewayClass. This
GatewayClass configures Regional External Application Load Balancers for single
clusters.

For more information, see [Configure network tier for Gateway IP addresses](https://cloud.google.com/kubernetes-engine/docs/how-to/deploying-gateways#configure-network-tier).

#### (2025-R35) Version updates

GKE cluster versions have been updated.

**New versions available for upgrades and new clusters.**

The following versions are now available for new GKE clusters, and for
manual control plane upgrades and node upgrades for existing clusters. For more
information about versioning and upgrades, see [GKE versioning and\
support](https://cloud.google.com/kubernetes-engine/versioning) and [About GKE\
cluster upgrades](https://cloud.google.com/kubernetes-engine/upgrades).

### Rapid channel

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1135000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1005000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.3-gke.1392000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Rapid channel:
 - 1.30.12-gke.1414000
 - 1.31.11-gke.1036000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
 - 1.33.3-gke.1250000
 - 1.33.3-gke.1266000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

### Regular channel

- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
 - [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
- The following versions are no longer available in the Regular channel:
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.32.6-gke.1096000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

### Stable channel

- Version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.30.12-gke.1390000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012)
 - [1.31.11-gke.1002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.6-gke.1096000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1340000
 - 1.31.10-gke.1034000
 - 1.32.6-gke.1025000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.12-gke.1372000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.31.10-gke.1067000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13110) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.12-gke.1372000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.31.10-gke.1067000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13110) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.32 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

### Extended channel

- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2527000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1713000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
 - [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2488000
 - 1.28.15-gke.2547000
 - 1.29.15-gke.1656000
 - 1.29.15-gke.1756000
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.32.6-gke.1096000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2507000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2507000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1686000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

### No channel

- The following versions are now available:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1135000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1005000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.3-gke.1392000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1135000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1005000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.3-gke.1392000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1340000
 - 1.31.10-gke.1034000
 - 1.32.6-gke.1013000
 - 1.33.1-gke.1584000
 - 1.33.3-gke.1250000
 - 1.33.3-gke.1266000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.31 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.32 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

Starting in GKE 1.33.3-gke.1136000, the validation of the
HealthCheckPolicy CRD is now performed earlier by GKE Gateway.
Hence, certain invalid policies are now rejected by `kubectl`. The resulting
error message will specify why the policy is invalid.

#### (2025-R35) Version updates

- The following versions are now available in the Extended channel:
 - [1.28.15-gke.2527000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1713000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
 - [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
- The following versions are no longer available in the Extended channel:
 - 1.28.15-gke.2488000
 - 1.28.15-gke.2547000
 - 1.29.15-gke.1656000
 - 1.29.15-gke.1756000
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.32.6-gke.1096000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.27 to version [1.28.15-gke.2507000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.28 to version [1.28.15-gke.2507000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.29 to version [1.29.15-gke.1686000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Extended channel will be upgraded from version 1.32 to version [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

#### (2025-R35) Version updates

- The following versions are now available:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1135000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1005000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.3-gke.1392000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following node versions are now available:
 - [1.28.15-gke.2564000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.28.md#v12815)
 - [1.29.15-gke.1773000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.29.md#v12915)
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1135000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1005000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.3-gke.1392000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available:
 - 1.30.12-gke.1340000
 - 1.31.10-gke.1034000
 - 1.32.6-gke.1013000
 - 1.33.1-gke.1584000
 - 1.33.3-gke.1250000
 - 1.33.3-gke.1266000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.29 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.31 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled will be upgraded from version 1.32 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

#### (2025-R35) Version updates

- Version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) is now the default version for cluster creation in the Rapid channel.
- The following versions are now available in the Rapid channel:
 - [1.30.14-gke.1059000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1135000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.31.12-gke.1014000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13112)
 - [1.32.8-gke.1005000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.32.8-gke.1026000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1328)
 - [1.33.3-gke.1392000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
 - [1.33.4-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1334)
- The following versions are no longer available in the Rapid channel:
 - 1.30.12-gke.1414000
 - 1.31.11-gke.1036000
 - 1.32.6-gke.1125000
 - 1.33.2-gke.1240000
 - 1.33.3-gke.1250000
 - 1.33.3-gke.1266000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.29 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.30 to version [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.31 to version [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.32 to version [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Rapid channel will be upgraded from version 1.33 to version [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333) with this release.

#### (2025-R35) Version updates

- The following versions are now available in the Regular channel:
 - [1.30.14-gke.1011000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13014)
 - [1.31.11-gke.1064000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.7-gke.1016000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1327)
 - [1.33.3-gke.1136000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.33.md#v1333)
- The following versions are no longer available in the Regular channel:
 - 1.30.12-gke.1390000
 - 1.31.11-gke.1002000
 - 1.32.6-gke.1096000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.29 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.30 to version [1.30.12-gke.1414000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.31 to version [1.31.11-gke.1036000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Regular channel will be upgraded from version 1.32 to version [1.32.6-gke.1125000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

#### (2025-R35) Version updates

- Version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) is now the default version for cluster creation in the Stable channel.
- The following versions are now available in the Stable channel:
 - [1.30.12-gke.1390000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012)
 - [1.31.11-gke.1002000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13111)
 - [1.32.6-gke.1096000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326)
- The following versions are no longer available in the Stable channel:
 - 1.30.12-gke.1340000
 - 1.31.10-gke.1034000
 - 1.32.6-gke.1025000
- Auto-upgrade targets are now available for the following minor versions:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.29 to version [1.30.12-gke.1372000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.31.10-gke.1067000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13110) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.
- The following patch-only version auto-upgrade targets are now available for clusters with [maintenance exclusions](https://cloud.google.com/kubernetes-engine/docs/concepts/maintenance-windows-and-exclusions#exclusions) or other factors preventing minor version upgrades:
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.30 to version [1.30.12-gke.1372000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.30.md#v13012) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.31 to version [1.31.10-gke.1067000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.31.md#v13110) with this release.
 - Control planes and nodes with auto-upgrade enabled in the Stable channel will be upgraded from version 1.32 to version [1.32.6-gke.1060000](https://github.com/kubernetes/kubernetes/blob/master/CHANGELOG/CHANGELOG-1.32.md#v1326) with this release.

**Google SecOps**

[Enhanced curated detections](https://docs.cloud.google.com/chronicle/docs/detection/use-curated-detections) has been enhanced with composite detection content for Mandiant Hunt Cloud Classification, including AWS, GCP, and Azure. This rule pack is available for Mandiant Threat Defense (MTD) customers with a Google Security Operations Enterprise or Enterprise Plus license.

**Google SecOps SIEM**

[Enhanced curated detections](https://docs.cloud.google.com/chronicle/docs/detection/use-curated-detections) has been enhanced with composite detection content for Mandiant Hunt Cloud Classification, including AWS, GCP, and Azure. This rule pack is available for Mandiant Threat Defense (MTD) customers with a Google Security Operations Enterprise or Enterprise Plus license.

[Enhanced curated detections](https://docs.cloud.google.com/chronicle/docs/detection/use-curated-detections) has been enhanced with composite detection content for Mandiant Hunt Cloud Classification, including AWS, GCP, and Azure. This rule pack is available for Mandiant Threat Defense (MTD) customers with a Google Security Operations Enterprise or Enterprise Plus license.

**Looker Studio**

**Sort table charts by up to 10 fields**

Report creators can now set up to sort 10 fields for table charts, including fields that are not selected in the chart.

[Learn more about sorting table charts.](https://cloud.google.com/looker/docs/studio/table-reference#sort)

**NOTE: This feature was not released on 8/21, and will instead be included in a later release.**

**Looker connector respects LookML `value_format` property**

When you're using the Looker connector, value formats that you apply using the `value_format` LookML property will now be displayed in Looker Studio reports. You can
[view and edit the value format](https://cloud.google.com/looker/docs/studio/format-fields-in-reports) as usual.

Note that the syntax for
[conditional formatting using `value_format`](https://cloud.google.com/looker/docs/best-practices/how-to-conditional-formatting-with-value_format)
is not supported in Looker Studio.

**Partner connection launch update**

The following partner connectors have been added to the [Looker Studio Connector Gallery](https://lookerstudio.google.com/data):

- [Shopify](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbz4pWVRzSmsZW5GTiNRCIpoht5cIvXdVKZZOaqxEfn0o2AeiUu03FvmuF2eVjLf9g) by Master Metrics
- [Tienda Nube](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzy6be4NcuLE1dPNEEe2lYloTtOeTMKKdg1PiNUhSsBKI4WHNdeDlzvUnP0x-IJMU5C1w) by Master Metrics
- [Google Merchant Center](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyH7vTUbfM8dee-rd81Kz_26ocBFSoYk5ashmL-iS_DTHOKC3VpV6jYDioapM0VnW9-) by Dataslayer
- [Google Keyword Planner](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbx_qZeerLIkOSSKF4qfh_DHegtRtfqY3LkNIZ2iDck99LOu4kASb5tGYMuWEwDCXjhOAA) by Dataslayer
- [Mangools SERPWatcher](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbxuzqyOw81C5Sx4fgdVOKzlbb0x69yG8KMDB1TBeAjkYZ9RAZKYRAsFsuSmlo7yiUa1) by Mangools.com
- [Pipedrive](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzc5VI3ryJ9r5Co7W6gNhHWCQ60p5rgv1JQkaHTHwSLaDvVDunEAFY2ey0RhRvWBhez) by Master Metrics
- [Facebook ads](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbyJwICE7-IUO7G-yqJH4iITJdy-qiBwP7GR3BNaVMczYA5Gl1nTBCBmvKVnE5grXZEJLg) by Middly
- [Google Merchant Center](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbzwXq_I2JzUW7fP30S8Yt3yw4uuL7a-42QA01Gs9iffFzmS-M7tTkqGqJUiGVO-MogMXQ) by Windsor.ai
- [FB Page Data with AI](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbx-evkBGl7tOmW2bcZI8uRyXRN8ptAeJTS2DBG0ohaevHOGEDtcdw50vdZOOh3eedHzYw) by Picometrics
- [LinkedIn Ads with AI](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbwXBQ2mJsc6zzvMRDCWF7FjFJ6ZM3uI8WEx7pRrJw_pYTBdVTOqeUK4Z0fw6xVlLEr5dw) by Picometrics
- [快客-GA4串接](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbwtc-WNl6I2iqns2CQpY34pAYt06imqcWEwsOnrbTkQUPMj0SS1lEdvl1m5tVG0Aat2gQ) by 黑客數位
- [seoClarity Keyword Tags](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbwUeVIqa3zSmvfOllVOl1UxuyyXWDA3QyBIteGXbgtk6QpfCEBCiz-rVQqHRi1BWhuKtA) by seoClarity
- [GA4 with AI insights](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbwobh-FYFmkvolmDFbwiNe4In4bCXdbybZqmVk0AvwD8HXpZUY_d9Vf3tEqpsytvx_A) by Picometrics
- [Tracktest Company Results](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbxz_-3GaMOZCSqIWbgkUYHVw90nLr5UnEEN3lOzaM9w6wlnRX6SerL_rAYqogqJ6Dk) by Tracktest s.r.o.
- [快客-GAds 串接](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycby-veEILFCeH1iAWDuRoS4nECtdAcd7AIQetfQw0uwf8qTgqB_eHdqBtzXj-_t9RHjD) by 黑客數位
- [Salesforce](https://lookerstudio.google.com/c/datasources/create?connectorId=AKfycbze1haIhtOD6hugcWx0fXEkHzvhUfppQtMxgsotU8BBGq0KdBziOvaYWx-5cQGWBxkmBA) by Adzviser

**Secure Source Manager**

You can now use a Google-managed certificate when you create a [create a Private Service Connect Secure Source Manager instance](https://cloud.google.com/secure-source-manager/docs/create-private-service-connect-instance#create-private-service-connect-instance).

**Text-to-Speech**

Chirp 3: Instant custom voice supports new input audio encodings `PCM`, `MP3`, and `M4A`, with any sample rate. For more information, see the [Chirp 3: Instant custom voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice) page.

**Transcoder API**

You can automatically generate subtitle from your input video. For more information, see [Configure automatically generated subtitles](https://docs.cloud.google.com/transcoder/docs/how-to/configure-auto-generated-subtitles).

You can process videos with significant number of missing frame by using the `fill_content_gaps` field. For more information, see [troubleshooting guide](https://docs.cloud.google.com/transcoder/docs/troubleshooting#quality-issues)

**Vertex AI**

**Vertex AI Agent Engine**

Agent Engine now supports the following enterprise security features:

- You can now deploy your agents in a private VPC environment, configuring a Private Service Connect interface, to ensure data privacy and meet security and compliance requirements. For more information, see [Configure Private Service Connect interface](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i).

- You can now use your own [customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/manage/access#cmek) to protect data at rest.

- You can now specify [customized resource controls](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#customized-resource-controls), such as the minimum and maximum number of application instances, resource limits for each container, and concurrency for each container.

- As a part of Vertex AI, Vertex AI Agent Engine supports [HIPAA](https://cloud.google.com/security/compliance/hipaa) workloads.


For more information, see [Agent Engine overview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview#enterprise_security).

## August 20, 2025

**AlloyDB for PostgreSQL**

You can save and manage your SQL scripts in AlloyDB Studio. This feature is in [Preview](https://cloud.google.com/products#product-launch-stages). For more information, see [Saved queries overview](https://cloud.google.com/alloydb/docs/saved-queries).

**Apigee UI**

On August 20, 2025, we released an updated version of the Apigee UI.

**Added Name column to API Products table**

Added a column to the [API Products table](https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products#productdetails) to display the product name. You can now filter and sort by the product name. The link to the API product detail page is now in the **Name** column instead of the **Display Name** column.

**Backup for GKE**

You can use custom constraints with Organization Policy to provide more granular control over specific fields for some Backup for GKE resources. For more information, see [Manage Backup for GKE resources using custom constraints](https://cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/create-custom-constraints). This feature is generally available ( [GA](https://cloud.google.com/products#product-launch-stages)).

**Cloud Run**

For Cloud Run source deployed services and functions with [GPU enabled](https://cloud.google.com/run/docs/configuring/services/gpu), Cloud Run defaults to using Cloud Build's `e2-highcpu-8` machine type for the build process when you use the `gcloud beta run` command (Preview). This change allows for higher CPU support and faster build times, and also leads to a moderate increase in the overall cost of your service.

**Compute Engine**

You can use instant snapshots to back up Extreme Persistent Disk volumes. For more information, see [About instant snapshots](https://docs.cloud.google.com/compute/docs/disks/instant-snapshots).

**Dataproc Metastore**

Backported HIVE-26882 to version 3.1.2. Hive Metastore now supports performing transactional checks of table parameters before altering a table.

Backported HIVE-28121 to version 3.1.2. Hive Metastore now uses direct SQL for transactionally altering table parameters.

**Google Cloud Contact Center as a Service**

**Version 3.37 is released**

All release notes published on this date are part of version 3.37.

The timing of the update to your instance depends on the deployment schedule that you have chosen. For more information, see [Deployment schedules](https://cloud.google.com/contact-center/ccai-platform/docs/deployment-schedules).

**Restrict email transfers**

You can now configure your instance to prevent users with the agent role from transferring email sessions to other agents. Agents can still assign unassigned emails to themselves, and users with the manager role can still transfer email sessions from agent to agent.

Administrators: There's a new **Transfer Restrictions** pane at **Settings > Queue > Email > Edit / View > \[queue\] > Transfer Restrictions > Configure**.

For more information, see [Prevent email reassignment](https://cloud.google.com/contact-center/ccai-platform/docs/prevent-email-reassignment).

**Skip the connecting message playback**

You can now configure your instance to skip playback of the connecting message when calls are connected to agents.

Administrators: The **Settings > Call > Call Details** pane contains a new **Skip the Connecting Message playback** checkbox.

For more information, see [Configure global call settings](https://cloud.google.com/contact-center/ccai-platform/docs/call-settings#configure-global-call-settings).

**Workforce Management terminology update**

We've updated the terminology in the Workforce Management interface to align with Google Cloud CCaaS terminology. For example, we've changed "supervisor" to "manager", "employee" to "agent", and "Supervisor Portal" to "Manager Portal".

**Generative knowledge assist is available in Agent Desktop**

Generative knowledge assist is now available in Agent Desktop as a widget that you can drag into a desktop panel.

For more information, see [Create desktop layouts](https://cloud.google.com/contact-center/ccai-platform/docs/agent-desktop-create-desktop-layouts).

**Generative knowledge assist is available in the agent adapter**

Generative knowledge assist is now available in the agent adapter.

**Web SDK version 3.37**

Starting with version 3.37, web SDK releases align with portal releases and share the same version number.

Web SDK version 3.37 includes the following update: we've improved the accessibility of the web SDK to be in compliance with the European Accessibility Act.

**New advanced reporting dashboards**

The following new advanced reporting dashboards are available:

- **Missed interactions**. Get data on missed interactions to help you optimize operations. For more information, see [Missed interactions dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-missed-interactions).
- **Failed sessions**. Get insight into why your sessions are failing. For more information, see [Failed sessions dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-failed-sessions).
- **Screen share**. Get data on your agents' Screen Share interactions with end-users. For more information, see [Screen shared dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-screenshare).
- **CSAT**. Get insights into the customer satisfaction (CSAT) ratings that end-users give to their sessions with agents. For more information, see [CSAT dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-csat).
- **Dispositions**. Get disposition information to gain insights into common end-user issues and concerns. For more information, see [Dispositions dashboards](https://cloud.google.com/contact-center/ccai-platform/docs/dashboards-dispositions).

The following issues were addressed in this release:

- Fixed an issue where a blank error message box appeared in the agent adapter when a call connected.
- Fixed an issue where the notification icon for a new message or event in the chat adapter didn't clear after the agent viewed the message or event.
- ~~Fixed a Conversational Insights issue where conversation recordings were split into a file for the human agent segment and a file for the virtual agent segment. Now all call segments are aggregated into a single recording file, which is more useful for conversational analysis.~~
- Fixed an issue where a single call was being reported as two separate calls after the following occurred: (1) A call was escalated from a virtual agent to a queue, (2) An agent clicked **Answer** in the agent adapter, and (3) The end-user hung up before the countdown was complete.
- Fixed an issue where agents were unsure whether their action of declining a call was taking effect. Now, after an agent declines a call, the **Decline** button changes to **Declining...**, the **Answer** button is deactivated, and a message displays indicating that the call was declined.
- Fixed the message that appeared in the agent adapter when an agent left a multi-party session. Instead of saying that the session will be transferred to the remaining agents(s), the message now says that the session will be transferred to the remaining participant(s). This is because the remaining participants might not be agents.
- Fixed an issue where administrators were unable to monitor or barge into calls.
- Fixed an issue where the **Decline** button didn't display or didn't work correctly in the agent adapter when the following occurred: (1) An agent was in an active call, and (2) The agent received a second call on their direct number.
- Fixed an issue where clearing the **Play Call Recording Message** checkbox in **Settings > Call > Call Details** pane didn't work if the queue was configured for human agents and virtual agents or virtual agents only.
- Fixed an issue where the **Transfer failed** error message failed to appear in the call adapter after the following occured: a transferred call wasn't answered before the unanswered call expiration time expired.
- Fixed an issue where an agent on a team that was assigned to a queue wasn't able to select their desired queue to make an outbound call. We also improved the text at **Settings > Call > Call Details > Queue Selection for Outbound Call** to better describe the call adapter behavior.
- Fixed an issue where the missed chat message didn't appear after the missed chat threshold expired.
- Fixed an issue where end-users were unable to download chat transcripts containing special characters, emoji, or redacted content.
- Fixed an issue with the web SDK where configuring custom system messages with empty quotes or NULL values didn't fully suppress the messages.
- Fixed an issue with the web SDK where some non-English characters in downloaded chat transcripts were appearing as question marks.
- Fixed an issue in Hubspot where recordings of transferred calls were failing to save.
- Fixed an issue in Salesforce where the **Call** button in the call adapter wasn't working for outbound calls to a phone number that was associated with a previous record.
- Fixed an issue where the data in reports didn't match the data in the dashboards.
- Fixed an issue where virtual agent calls using Dialogflow CX failed, ending unexpectedly.
- Fixed two cross-site scripting vulnerabilities in the agent adapter.
- Fixed an issue where deltacast selected the agent with the longest time in the Available status instead of the agent with the longest time since their last customer interaction.
- Fixed an issue where escalations from a virtual agent to a human agent failed, and audio from the last agent response before human agent escalation was truncated.
- Fixed an issue where transcriptions weren't being created for IVR calls.
- Fixed an issue where agents could become stuck in wrap-up status, particularly with concurrent calls or quick callbacks.

**Google Kubernetes Engine**

A fix is available for an issue where the `device-fs-monitor` component in the
Node Problem Detector generated false `ReadOnlyLocalSSDDetected` warnings on
nodes that did not have local SSDs. This could cause customer confusion and
distracting warnings.

The fix is available in the following GKE versions:

- 1.32.6-gke.1096000 and later
- 1.33.0-gke.1712000 and later

**Google SecOps**

**New rules added to rule pack**

Curated Detections has been enhanced with additional Chrome Enterprise Premium Browser Threat detections. The following rules have been added to the rule pack:

- Dangerous Download with Matching Hashes by multiple users in Chrome Management

- GTI High Severity File Download Event in Chrome Management

- GTI Medium Severity File Download Event in Chrome Management

- GTI Low Severity File Download Event in Chrome Management

- Safe-browsing High Severity File Download Event in Chrome Management

- Multiple Dangerous Download Events by same user in Chrome Management

- Url Event to Newly Created Domain in Chrome Management


**Composite detections are now generally available**

The [composite detections](https://docs.cloud.google.com/chronicle/docs/secops/release-notes#April_23_2025) feature is now in General Availability. Composite detections lets you link multiple YARA-L rules to detect complex, multistage threats. This capability enhances detection by correlating alerts that individual rules might not detect.

For more information, see [Overview of composite detections](https://docs.cloud.google.com/chronicle/docs/detection/composite-detections).

**Google SecOps Marketplace**

**CrowdStrike Falcon**: Version 63.0

- Updated processing of `On-Demand Scan` alerts in the following connector:

 - **Crowdstrike Falcon - Alerts Connector**

**Google Chronicle**: Version 64.0

- Added support for aggregated searches in the following action:

 - **Execute UDM Query**

**Microsoft Graph Mail**: Version 30.0

- Improved handling of `Case Name Template` in the following connector:

 - **Microsoft Graph Mail - Microsoft Graph Mail Connector**

**Microsoft Graph Mail Delegated**: Version 6.0

- Improved handling of `Case Name Template` in the following connector:

 - **Microsoft Graph Mail Delegated - Microsoft Graph Mail Delegated Connector**

**Google SecOps SIEM**

**New rules added to rule pack**

Curated Detections has been enhanced with additional Chrome Enterprise Premium Browser Threat detections. The following rules have been added to the rule pack:

- Dangerous Download with Matching Hashes by multiple users in Chrome Management

- GTI High Severity File Download Event in Chrome Management

- GTI Medium Severity File Download Event in Chrome Management

- GTI Low Severity File Download Event in Chrome Management

- Safe-browsing High Severity File Download Event in Chrome Management

- Multiple Dangerous Download Events by same user in Chrome Management

- Url Event to Newly Created Domain in Chrome Management


**New rules added to rule pack**

Curated Detections has been enhanced with additional Chrome Enterprise Premium Browser Threat detections. The following rules have been added to the rule pack:

- Dangerous Download with Matching Hashes by multiple users in Chrome Management

- GTI High Severity File Download Event in Chrome Management

- GTI Medium Severity File Download Event in Chrome Management

- GTI Low Severity File Download Event in Chrome Management

- Safe-browsing High Severity File Download Event in Chrome Management

- Multiple Dangerous Download Events by same user in Chrome Management

- Url Event to Newly Created Domain in Chrome Management


**Composite detections are now generally available**

The [composite detections](https://docs.cloud.google.com/chronicle/docs/secops/release-notes#April_23_2025) feature is now in General Availability. Composite detections lets you link multiple YARA-L rules to detect complex, multistage threats. This capability enhances detection by correlating alerts that individual rules might not detect.

For more information, see [Overview of composite detections](https://docs.cloud.google.com/chronicle/docs/detection/composite-detections).

**Composite detections are now generally available**

The [composite detections](https://docs.cloud.google.com/chronicle/docs/secops/release-notes#April_23_2025) feature is now in General Availability. Composite detections lets you link multiple YARA-L rules to detect complex, multistage threats. This capability enhances detection by correlating alerts that individual rules might not detect.

For more information, see [Overview of composite detections](https://docs.cloud.google.com/chronicle/docs/detection/composite-detections).

**CrowdStrike Falcon**: Version 63.0

- Updated processing of `On-Demand Scan` alerts in the following connector:

 - **Crowdstrike Falcon - Alerts Connector**

**Google Chronicle**: Version 64.0

- Added support for aggregated searches in the following action:

 - **Execute UDM Query**

**Microsoft Graph Mail**: Version 30.0

- Improved handling of `Case Name Template` in the following connector:

 - **Microsoft Graph Mail - Microsoft Graph Mail Connector**

**Microsoft Graph Mail Delegated**: Version 6.0

- Improved handling of `Case Name Template` in the following connector:

 - **Microsoft Graph Mail Delegated - Microsoft Graph Mail Delegated Connector**

**Google SecOps SOAR**

**CrowdStrike Falcon**: Version 63.0

- Updated processing of `On-Demand Scan` alerts in the following connector:

 - **Crowdstrike Falcon - Alerts Connector**

**Google Chronicle**: Version 64.0

- Added support for aggregated searches in the following action:

 - **Execute UDM Query**

**Microsoft Graph Mail**: Version 30.0

- Improved handling of `Case Name Template` in the following connector:

 - **Microsoft Graph Mail - Microsoft Graph Mail Connector**

**Microsoft Graph Mail Delegated**: Version 6.0

- Improved handling of `Case Name Template` in the following connector:

 - **Microsoft Graph Mail Delegated - Microsoft Graph Mail Delegated Connector**

**Security Command Center**

[Issues, chokepoints (for Google Cloud), and predefined security graph rules](https://docs.cloud.google.com/security-command-center/docs/issues-overview)
have been released to
[General Availability](https://cloud.google.com/products#product-launch-stages).

Send feedback

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2025-10-18 UTC.