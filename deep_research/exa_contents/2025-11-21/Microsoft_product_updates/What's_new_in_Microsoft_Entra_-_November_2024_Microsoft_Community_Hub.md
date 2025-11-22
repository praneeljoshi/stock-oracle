# What's new in Microsoft Entra - November 2024 | Microsoft Community Hub

**URL**: https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra---november-2024/4253152

**Author**: ShobhitSahay

**Published**: 2024-12-06T00:00:00.000Z

![Image](https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/bS00MjUzMTUyLXFmcGZEcg?revision=5)

---

## Blog Post

Microsoft Entra Blog

11 MIN READ

# What's new in Microsoft Entra - November 2024

[ShobhitSahay](https://techcommunity.microsoft.com/users/shobhitsahay/229334)

Microsoft

Dec 06, 2024

## Learn about the latest features and change announcements across Microsoft Entra.

The identity security landscape is advancing at an unprecedented pace. As global events and rapidly evolving AI reshape the cybersecurity environment, maintaining security has become more critical than ever. To address the escalating scale and impact of cyberattacks, Microsoft introduced the [Secure Future Initiative (SFI)](https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative?msockid=31a0906fdeb0658912808276df9c6461), a cohesive initiative that harnesses Microsoft’s full capabilities to enhance cybersecurity across our organization and products. This initiative reflects both internal insights and invaluable feedback from customers, governments, and partners, guiding us to focus on the most meaningful ways to shape the future of security.

At [Microsoft Ignite](https://ignite.microsoft.com/en-US/home) last month, we announced several key updates to stay ahead of the evolving threat landscape and secure access in the AI era, including:

- **Security Copilot in Microsoft Entra:** Expanding the public preview to embed Security Copilot directly into the Microsoft Entra admin center, enabling easy access to identity insights within the admin experience.
- **Enhancements in Microsoft Entra Private Access**: Introducing new capabilities like Quick Access Policies, App Discovery, Private Domain Name System (DNS), and Network Connectors.
- **Advancements in Microsoft Entra Internet Access:** Adding support for Continuous Access Evaluation (CAE) and Transport Layer Security (TLS) inspection.
- **Real-time password spray detection** in Microsoft Entra ID Protection.
- **Device-bound passkey support** in Microsoft Authenticator for iOS and Android.
- **Native authentication** in Microsoft Entra External ID.
- **What’s new** in Microsoft Entra experience and **Health monitoring**.

For a deeper dive into these updates, read the blog, ‘ [Ignite: AI and SASE innovations in Microsoft Entra](https://techcommunity.microsoft.com/blog/identity/ignite-ai-and-sase-innovations-in-microsoft-entra/2747278)’ on the Microsoft Community Hub.

And today, we’re sharing security improvements and innovations across Microsoft Entra from October to November 2024, organized by product for easier navigation.

To learn more, watch the video What’s new in Microsoft Entra for a quick overview of product updates, and explore the [What’s new](https://aka.ms/entra/whatsnew) blade in the Microsoft Entra Admin Center for detailed insights.

### Microsoft Entra ID

_New releases_

- [Dynamic Administrative Units](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/admin-units-members-dynamic)
- [Microsoft Entra Health Monitoring, Health Metrics Feature](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-microsoft-entra-health)
- [Log analytics sign-in logs schema is in parity with MSGraph schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

_Change announcements_

#### Security improvements

**Update to security defaults**

_\[Action may be required\]_

In line with Microsoft's [Secure Future Initiative](https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative), we’re [**removing the option to skip multifactor authentication (MFA) registration for 14 days when security defaults are enabled**](https://techcommunity.microsoft.com/blog/identity/update-to-security-defaults/4044868). All users will be required to register for MFA on their first login after security defaults are turned on. This change affects newly created tenants starting on December 2, 2024 and will be rolled out to existing tenants starting in January 2025.

**Enablement of passkeys in Authenticator for passkey (FIDO2) organizations with no key restrictions**

_\[Action may be required\]_

Starting mid-January 2025, after general availability of passkeys in Microsoft Authenticator, **organizations with the Passkey (FIDO2) authentication methods policy enabled without key restrictions will be enabled for passkeys in Microsoft Authenticator in addition to FIDO2 security keys**. In Security Info, users will have the option to add Passkey in Microsoft Authenticator as an authentication method. Additionally, when Conditional Access authentication strengths policy enforces passkey authentication, users without a passkey will be prompted to register a passkey in Microsoft Authenticator. Organizations that prefer not to enable this change should enable key restrictions in the Passkey (FIDO2) authentication methods policy. Click [here](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-authenticator-passkey) to learn more.

**Encrypted access tokens for Microsoft APIs**

_\[Action may be required\]_

As of October 2024, Microsoft is gradually enabling encrypted access tokens across more of its APIs. This change alters the format of access tokens for Microsoft-owned APIs.

**Action required:** Client applications should treat access tokens as opaque strings, meaning they should not attempt to read, inspect, or parse them. Only the web APIs that are the intended recipients of the access tokens should be parsing and validating them.

**Why this matters:** If applications rely on specific token formats, such as expecting a URI in the ‘aud’ claim rather than a GUID, these assumptions may cause functionality issues as token formats change.

If your client application currently parses access tokens, please review and update your code in line with best practices outlined on the Microsoft Identity Platform [documentation](https://learn.microsoft.com/en-us/entra/identity-platform/identity-platform-integration-checklist).

**Change in format for aud claim in access tokens for Microsoft Graph**

_\[Action may be required\]_

Considering our ongoing commitment to security, we’re making a minor change to tokens issued for Microsoft Graph after January 15, 2025.  In rare cases, this may cause impact to applications  _if_ the client application is parsing the access token and expecting a specific format of the [_aud_ claim](https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference#payload-claims).

As described in [documentation](https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens), access tokens should be parsed and validated only by the resource API, and client applications should treat the access token as an opaque string to avoid impact from this or future changes.

**Ensure the right people can continue to access security advisories in Azure Service Health**

_\[Action may be required\]_

To ensure sensitive security advisories are only received by people with elevated permissions, we’re making [changes to role-based access control](https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access?branch=pr-en-us-255499) (RBAC) in Azure Service Health beginning February 28, 2025. To make the change, we’ll:

- Introduce a new version of the Resource Health API on February 28, 2025, which ensures security advisory events will only be accessible to privileged users.
- Enable RBAC for security advisory events in the Azure portal on August 31, 2025.
- Enable RBAC for security advisory events in Azure Resource Graph on September 15, 2025.

These changes may impact you if you receive security advisories in one of the ways listed below.

#### Required action

**If you’re using the Azure portal:**

- Review your [security RBAC assignments](https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access?branch=pr-en-us-255499) before August 31, 2025 and make changes or additions as needed.

**If you access events through Resource Health API:**

- Update to the new Resource Health API before old versions are deprecated on September 15, 2025.
- Use [FetchEventDetails](https://learn.microsoft.com/en-us/rest/api/resourcehealth/event/fetch-details-by-subscription-id-and-tracking-id?view=rest-resourcehealth-2024-02-01&tabs=HTTP) to view sensitive security information going forward.

**If you’re using Azure Resource Graph:**

- Review the [ServiceHealthResources properties](https://learn.microsoft.com/azure/service-health/resource-graph-samples?tabs=azure-cli) that will require elevated access and make changes or additions before September 15, 2025.

Visit [Microsoft Learn](https://learn.microsoft.com/azure/service-health/stay-informed-security) to read more about these changes and stay informed about Azure security issues.

**Public preview refresh - Hardware OATH tokens**

_\[Action may be required\]_

On November 14, we launched a new version of the Hardware OATH tokens public preview. This update supports end-user self-assignment, activation, and delegated admin access. For more details, refer to the [public documentation](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview).

To take advantage of this update, create tokens using the [MS Graph API](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-manage-oath-tokens). The new experience will run alongside the legacy version until its deprecation, which will be announced through ‘ [What's new in Microsoft Entra?’](https://aka.ms/entra/whatsnew) and M365 Message Center posts.

To migrate now, remove tokens from the old system and recreate them in the new one using MS Graph. At General Availability, an MS Graph API will be available for per-user token migration without user disruption.

**Entra ID: Expansion of WhatsApp as an MFA one-time passcode delivery channel**

_\[Action may be required\]_

Starting December 2024, users in India and other countries may start receiving MFA text messages via WhatsApp. Only users that are enabled to receive MFA text messages as an authentication method and already have WhatsApp on their phone will get this experience. If a user with WhatsApp on their device is unreachable or doesn’t have internet connectivity, they will quickly fall back to the regular SMS channel. In addition, users receiving OTPs via WhatsApp for the first time will be notified of the change in behavior via SMS text message.

If you’re a Microsoft Entra workforce customer and currently leverage the text-message authentication method, we recommend you notify your helpdesk about this upcoming change. Additionally, if you don’t want your users to receive MFA text messages through WhatsApp, you may disable text messages as an authentication method in your organization. Please note that we highly encourage organizations to move to using more modern, secure methods like Microsoft Authenticator and passkeys in favor of telecom and messaging app methods. This feature update is available by default. Review our [phone authentication documentation](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-phone-options) to learn more.

This rollout will happen automatically with no admin action required. You may want to notify your users about this change and update any relevant documentation as appropriate.

#### Identity modernization

**Important update: Azure AD Graph retirement**

_\[Action may be required\]_

The [retirement of the Azure AD Graph API service](https://techcommunity.microsoft.com/t5/microsoft-entra-blog/june-2024-update-on-azure-ad-graph-api-retirement/ba-p/4094534) began on September 2024 and will eventually impact both new and existing applications. We’re now completing the deployments of the first phase of Azure AD Graph retirement, and new applications will not be able to use Azure AD Graph APIs unless they’re configured for extended access. Microsoft Graph is the replacement for Azure AD Graph APIs, and we strongly recommend immediately migrating use of Azure AD Graph APIs to Microsoft Graph and limiting any further development using Azure AD Graph APIs.

**Timeline for incremental retirement of Azure AD Graph API service**

| | | |
| --- | --- | --- |
| **Phase start date** | **Impact on existing apps** | **Impact on new apps** |
| September 1, 2024 | None. | New apps are blocked from using Azure AD Graph APIs, unless the app is configured to allow extended Azure AD Graph access by setting [blockAzureAdGraphAccess](https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors) to false.   Any new apps must use Microsoft Graph |
| February 1, 2025 | Application is unable make requests to Azure AD Graph APIs unless it is configured to allow extended Azure AD Graph access by setting [blockAzureAdGraphAccess](https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors) to false. |
| July 1, 2025 | Azure AD Graph is fully retired. No Azure AD Graph API requests will function. |

_Required action_

To avoid service disruptions, please follow [our instructions](https://aka.ms/AzureADGraphMigration) to migrate applications to Microsoft Graph APIs.

**If you need to extend Azure AD Graph access for an app to July 2025**

If you have not fully completed app migrations to Microsoft Graph, you can extend this retirement. If you set the blockAzureADGraphAccess attribute to false in the application’s [authenticationBehaviors](https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors%22%20/t%20%22_blank) configuration, the application will be able to use Azure AD Graph APIs through June 30, 2025. Further documentation can be found [here](https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors?tabs=http#allow-extended-azure-ad-graph-access-until-june-30-2025).

New applications will receive a **403 error** when attempting to access Azure AD Graph APIs unless this setting is set to false. For all existing applications that will not complete migration to Microsoft Graph in 2024, plan to set this configuration now.

**If you need to find Applications in your tenant using Azure AD Graph APIs**

We’ve provided [two Entra recommendations](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/recommendation-migrate-to-microsoft-graph-api) that show information about applications and service principals that are actively using Azure AD Graph APIs in your tenant. These new recommendations can support your efforts to identify and migrate the impacted applications and service principals to Microsoft Graph.

_References:_

- [Migrate from Azure Active Directory (Azure AD) Graph to Microsoft Graph](https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-overview)
- [Azure AD Graph app migration planning checklist](https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-planning-checklist)
- [Azure AD Graph to Microsoft Graph migration FAQ](https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-faq)

**Important update: AzureAD and MSOnline PowerShell retirement**

_\[Action may be required\]_

As of March 30, 2024, the legacy Azure AD PowerShell, Azure AD PowerShell Preview, and MS Online modules [are deprecated](https://techcommunity.microsoft.com/t5/microsoft-entra-blog/important-update-deprecation-of-azure-ad-powershell-and-msonline/ba-p/4094536). These modules will **continue to function** through March 30, 2025, after which they will be retired and stop functioning. [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/en-us/powershell/microsoftgraph/overview?view=graph-powershell-1.0) is the replacement for these modules and you should migrate your scripts to Microsoft Graph PowerShell SDK as soon as possible.

To help you identify usage of Azure AD PowerShell in your tenant, you can use the [Entra Recommendation](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations) titled **Migrate Service Principals from the retiring Azure AD Graph APIs to Microsoft Graph**. This recommendation will show vendor applications that are using Azure AD Graph APIs in your tenant, including AzureAD PowerShell. Microsoft Entra [Sign-In Logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins) can also be used to identify logins made from MS Online and Azure AD PowerShell in your tenant. Sign-in events (interactive and non-interactive) with the application name **Azure Active Directory PowerShell** are made by MS Online and/or Azure AD PowerShell clients.

We’re making substantial new and future investments in the PowerShell experience for managing Microsoft Entra, with the public preview of the [Microsoft Entra PowerShell](https://aka.ms/EntraPSPreview) module. This new module builds upon the Microsoft Graph PowerShell SDK and brings scenario-focused cmdlets. It’s fully interoperable with all cmdlets in the Microsoft Graph PowerShell SDK, enabling you to perform complex operations with simple, well-documented commands. The module also offers a backward compatibility option to simplify migration from the deprecated AzureAD Module.

**New free subscription rollout: Microsoft Entra ID Free**

_\[No action required\]_

Beginning on December 11, 2024, tenants created via signup for M365 products will include a new subscription labeled “Microsoft Entra ID Free.” This rollout will expand to cover all product signup flows by February 7, 2025.

For newly created tenants, this will appear in your list of billing subscriptions under “All Billing Subscriptions” in the Entra and Azure portals or on the “Subscriptions” page in the M365 Admin Center. This is a tenant-level subscription with no associated cost and requires no action.

In the future, this subscription will keep track of all new tenants created with the same billing account, allowing customers to maintain an inventory of all new tenants and demonstrate ownership of a tenant in case customers ever lose administrative access. For more information on what you can do right now to find all your tenants, please visit [https://aka.ms/TenantDiscoveryFAQ](https://aka.ms/TenantDiscoveryFAQ).

#### Enhancing user experience

**Suggested access packages in My Access**

_\[No action is required\]_

As communicated [earlier](https://techcommunity.microsoft.com/blog/identity/whats-new-in-microsoft-entra---september-2024/4253153), we're excited to introduce a new **_Microsoft Entra ID Governance_** feature in [My Access](https://myaccess.microsoft.com/): a curated list of _suggested_ access packages. This will allow users to quickly view the most relevant access packages (based off their peers' access packages and previous requests) without scrolling through a long list.  We’ll deploy this to all **_Microsoft_ Entra ID Governance** customers as an opt-in preview by the end of December, with in-product messaging to highlight the change. You may want to update any relevant documentation to reflect the refreshed UX as appropriate.

### Microsoft Entra ID Governance

_New releases_

- Microsoft [Entra Connect Sync Version 2.4.27.0 is now available](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history#24270)

_Change announcements_

**Deprecation of Microsoft Identity Manager (MIM) hybrid reporting to Microsoft Entra audit log feature**

_\[Action may be required\]_

The [MIM hybrid reporting feature](https://learn.microsoft.com/en-us/microsoft-identity-manager/working-with-identity-manager-hybrid-reporting), introduced with Microsoft Identity Manager (MIM) 2016, is being deprecated. This feature allowed the MIM hybrid reporting agent to send event logs from the MIM service to Microsoft Entra, enabling reports for password reset using self-service password reset (SSPR) and self-service group management (SSGM) in the Microsoft Entra audit log.  This is replaced by using Azure Arc agent to send those event logs to [Azure Monitor](https://learn.microsoft.com/en-us/microsoft-identity-manager/mim-azure-monitor-reporting), as this allows more flexible reports.  As of November 2025, the cloud endpoints used by the MIM hybrid reporting agent will no longer be available, and customers should transition to Azure Monitor or similar.  Other MIM and Entra ID Connect Health capabilities are unaffected by this deprecation.

### Microsoft Entra External ID

_New releases_

- [SMS as an MFA method in Microsoft Entra External ID](https://learn.microsoft.com/en-us/entra/external-id/customers/concept-multifactor-authentication-customers)

_Change announcements_

**Enhancements to Attribute Collection in Microsoft Entra External ID**

_\[No action is required\]_

Starting January 2025, we’re excited to announce an important update to the attribute collection page in Entra External ID. When users sign up, they will now see a persistent label next to each input field for both built-in and custom attributes. This enhancement serves two key purposes:

- **Improved Accessibility:** The persistent labels will help ensure compliance with accessibility standards, making the sign-up process more user-friendly for all.
- **Enhanced Context:** By clearly labeling each attribute collection field with the corresponding user attribute name, users will have better context, especially when values are pre-filled.

### Microsoft Entra Private Access

_New releases_

- [**Quick access policies**](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-quick-access)

_Best Regards,_

_Shobhit Sahay_

**Add to Favorites: What’s New in Microsoft Entra**

Stay informed about Entra product updates and actionable insights with [What’s New in Microsoft Entra](https://aka.ms/entra/whatsnew).  This new hub in the Microsoft Entra admin center offers you a centralized view of our roadmap and change announcements across the Microsoft Entra identity and network access portfolio.

**Learn more about Microsoft Entra**

Prevent identity attacks, ensure least privilege access, unify access controls, and improve the experience for users with comprehensive identity and network access solutions across on-premises and clouds.

- ⁠ [Microsoft Entra News and Insights \| Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/products/microsoft-entra/)
- ⁠ [⁠Microsoft Entra blog \| Tech Community](https://techcommunity.microsoft.com/t5/microsoft-entra-blog/bg-p/Identity)
- ⁠ [Microsoft Entra documentation \| Microsoft Learn](https://learn.microsoft.com/en-us/entra/)
- [Microsoft Entra discussions \| Microsoft Community](https://techcommunity.microsoft.com/t5/microsoft-entra/bd-p/Azure-Active-Directory)

Updated Mar 12, 2025

Version 2.0

[announcements and product news](https://techcommunity.microsoft.com/tag/announcements%20and%20product%20news?nodeId=board%3Amicrosoft-entra-blog)

Comment

[ShobhitSahay](https://techcommunity.microsoft.com/users/shobhitsahay/229334)

Microsoft

Joined October 17, 2018

Send Message

[View Profile](https://techcommunity.microsoft.com/users/shobhitsahay/229334)

[Microsoft Entra Blog](https://techcommunity.microsoft.com/category/microsoft-entra/blog/microsoft-entra-blog)

Stay informed on how to secure access for employees, customers, and non-human identities, from anywhere, to multicloud and on-premises resources, with comprehensive identity and network access solutions powered by AI.

"}},"componentScriptGroups({\\"componentId\\":\\"custom.widget.SocialSharing\\"})":{"\_\_typename":"ComponentScriptGroups","scriptGroups":{"\_\_typename":"ComponentScriptGroupsDefinition","afterInteractive":{"\_\_typename":"PageScriptGroupDefinition","group":"AFTER\_INTERACTIVE","scriptIds":\[\]},"lazyOnLoad":{"\_\_typename":"PageScriptGroupDefinition","group":"LAZY\_ON\_LOAD","scriptIds":\[\]}},"componentScripts":\[\]},"component({\\"componentId\\":\\"custom.widget.MicrosoftFooter\\"})":{"\_\_typename":"Component","render({\\"context\\":{\\"component\\":{\\"entities\\":\[\],\\"props\\":{}},\\"page\\":{\\"entities\\":\[\\"message:4253152\\"\],\\"name\\":\\"BlogMessagePage\\",\\"props\\":{},\\"url\\":\\"https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra---november-2024/4253152\\"}}})":{"\_\_typename":"ComponentRenderResult","html":"

- [Share on LinkedIn](\"https://www.linkedin.com/sharing/share-offsite/?url=page.url\")
- [Share on Facebook](\"https://www.facebook.com/share.php?u=page.url&t=page-name\")
- [Share on X](\"https://twitter.com/share?text=page-name&url=page.url\")
- [Share on Reddit](\"https://www.reddit.com/submit?url=page.url&title=page-name\")
- [Share on Bluesky](\"https://bsky.app/intent/compose?text=page-name%21%20%F0%9F%A6%8B%0Apage.url\")
- [Share on RSS](https://techcommunity.microsoft.com/%5C%22/t5/s/gxcuf89792/rss/Community%5C%22)
- [Share on Email](\"mailto:?body=page.url\")

"}},"componentScriptGroups({\\"componentId\\":\\"custom.widget.MicrosoftFooter\\"})":{"\_\_typename":"ComponentScriptGroups","scriptGroups":{"\_\_typename":"ComponentScriptGroupsDefinition","afterInteractive":{"\_\_typename":"PageScriptGroupDefinition","group":"AFTER\_INTERACTIVE","scriptIds":\[\]},"lazyOnLoad":{"\_\_typename":"PageScriptGroupDefinition","group":"LAZY\_ON\_LOAD","scriptIds":\[\]}},"componentScripts":\[\]},"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/community/NavbarDropdownToggle\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/community/NavbarDropdownToggle-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageCoverImage\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageCoverImage-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/nodes/NodeTitle\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/nodes/NodeTitle-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageTimeToRead\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageTimeToRead-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageSubject\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageSubject-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/users/UserLink\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/users/UserLink-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/users/UserRank\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/users/UserRank-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageTime\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageTime-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageBody\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageBody-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageCustomFields\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageCustomFields-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageRevision\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageRevision-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/common/QueryHandler\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/common/QueryHandler-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageReplyButton\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageReplyButton-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/messages/MessageAuthorBio\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/messages/MessageAuthorBio-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/users/UserAvatar\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/users/UserAvatar-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/ranks/UserRankLabel\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/ranks/UserRankLabel-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/tags/TagView/TagViewChip\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/tags/TagView/TagViewChip-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"components/users/UserRegistrationDate\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-components/users/UserRegistrationDate-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/nodes/NodeAvatar\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/nodes/NodeAvatar-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/nodes/NodeDescription\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/nodes/NodeDescription-1763103177988"}\],"cachedText({\\"lastModified\\":\\"1763103177988\\",\\"locale\\":\\"en-US\\",\\"namespaces\\":\[\\"shared/client/components/nodes/NodeIcon\\"\]})":\[{"\_\_ref":"CachedAsset:text:en\_US-shared/client/components/nodes/NodeIcon-1763103177988"}\]},"Theme:customTheme1":{"\_\_typename":"Theme","id":"customTheme1"},"User:user:-1":{"\_\_typename":"User","id":"user:-1","entityType":"USER","eventPath":"community:gxcuf89792/user:-1","uid":-1,"login":"Deleted","email":"","avatar":null,"rank":null,"kudosWeight":1,"registrationData":{"\_\_typename":"RegistrationData","status":"ANONYMOUS","registrationTime":null,"confirmEmailStatus":false,"registrationAccessLevel":"VIEW","ssoRegistrationFields":\[\]},"ssoId":null,"profileSettings":{"\_\_typename":"ProfileSettings","dateDisplayStyle":{"\_\_typename":"InheritableStringSettingWithPossibleValues","key":"layout.friendly\_dates\_enabled","value":"false","localValue":"true","possibleValues":\["true","false"\]},"dateDisplayFormat":{"\_\_typename":"InheritableStringSetting","key":"layout.format\_pattern\_date","value":"MMM dd yyyy","localValue":"MM-dd-yyyy"},"language":{"\_\_typename":"InheritableStringSettingWithPossibleValues","key":"profile.language","value":"en-US","localValue":null,"possibleValues":\["en-US","es-ES"\]},"repliesSortOrder":{"\_\_typename":"InheritableStringSettingWithPossibleValues","key":"config.user\_replies\_sort\_order","value":"DEFAULT","localValue":"DEFAULT","possibleValues":\["DEFAULT","LIKES","PUBLISH\_TIME","REVERSE\_PUBLISH\_TIME"\]}},"deleted":false},"CachedAsset:pages-1763103179316":{"\_\_typename":"CachedAsset","id":"pages-1763103179316","value":\[{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"BlogViewAllPostsPage","type":"BLOG","urlPath":"/category/:categoryId/blog/:boardId/all-posts/(/:after\|/:before)?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CasePortalPage","type":"CASE\_PORTAL","urlPath":"/caseportal","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CreateGroupHubPage","type":"GROUP\_HUB","urlPath":"/groups/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CaseViewPage","type":"CASE\_DETAILS","urlPath":"/case/:caseId/:caseNumber","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"InboxPage","type":"COMMUNITY","urlPath":"/inbox","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"HelpFAQPage","type":"COMMUNITY","urlPath":"/help","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"IdeaMessagePage","type":"IDEA\_POST","urlPath":"/idea/:boardId/:messageSubject/:messageId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"IdeaViewAllIdeasPage","type":"IDEA","urlPath":"/category/:categoryId/ideas/:boardId/all-ideas/(/:after\|/:before)?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"LoginPage","type":"USER","urlPath":"/signin","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"WorkstreamsPage","type":"COMMUNITY","urlPath":"/workstreams","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"BlogPostPage","type":"BLOG","urlPath":"/category/:categoryId/blogs/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"UserBlogPermissions.Page","type":"COMMUNITY","urlPath":"/c/user-blog-permissions/page","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ThemeEditorPage","type":"COMMUNITY","urlPath":"/designer/themes","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TkbViewAllArticlesPage","type":"TKB","urlPath":"/category/:categoryId/kb/:boardId/all-articles/(/:after\|/:before)?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1730819800000,"localOverride":null,"page":{"id":"AllEvents","type":"CUSTOM","urlPath":"/Events","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"OccasionEditPage","type":"EVENT","urlPath":"/event/:boardId/:messageSubject/:messageId/edit","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"OAuthAuthorizationAllowPage","type":"USER","urlPath":"/auth/authorize/allow","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"PageEditorPage","type":"COMMUNITY","urlPath":"/designer/pages","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"PostPage","type":"COMMUNITY","urlPath":"/category/:categoryId/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CreateUserGroup.Page","type":"COMMUNITY","urlPath":"/c/create-user-group/page","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForumBoardPage","type":"FORUM","urlPath":"/category/:categoryId/discussions/:boardId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TkbBoardPage","type":"TKB","urlPath":"/category/:categoryId/kb/:boardId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"EventPostPage","type":"EVENT","urlPath":"/category/:categoryId/events/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"UserBadgesPage","type":"COMMUNITY","urlPath":"/users/:login/:userId/badges","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"GroupHubMembershipAction","type":"GROUP\_HUB","urlPath":"/membership/join/:nodeId/:membershipType","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"MaintenancePage","type":"COMMUNITY","urlPath":"/maintenance","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"IdeaReplyPage","type":"IDEA\_REPLY","urlPath":"/idea/:boardId/:messageSubject/:messageId/comments/:replyId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"UserSettingsPage","type":"USER","urlPath":"/mysettings/:userSettingsTab","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"GroupHubsPage","type":"GROUP\_HUB","urlPath":"/groups","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForumPostPage","type":"FORUM","urlPath":"/category/:categoryId/discussions/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"OccasionRsvpActionPage","type":"OCCASION","urlPath":"/event/:boardId/:messageSubject/:messageId/rsvp/:responseType","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"VerifyUserEmailPage","type":"USER","urlPath":"/verifyemail/:userId/:verifyEmailToken","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"AllOccasionsPage","type":"OCCASION","urlPath":"/category/:categoryId/events/:boardId/all-events/(/:after\|/:before)?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"EventBoardPage","type":"EVENT","urlPath":"/category/:categoryId/events/:boardId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TkbReplyPage","type":"TKB\_REPLY","urlPath":"/kb/:boardId/:messageSubject/:messageId/comments/:replyId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"IdeaBoardPage","type":"IDEA","urlPath":"/category/:categoryId/ideas/:boardId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CommunityGuideLinesPage","type":"COMMUNITY","urlPath":"/communityguidelines","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CaseCreatePage","type":"SALESFORCE\_CASE\_CREATION","urlPath":"/caseportal/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TkbEditPage","type":"TKB","urlPath":"/kb/:boardId/:messageSubject/:messageId/edit","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForgotPasswordPage","type":"USER","urlPath":"/forgotpassword","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"IdeaEditPage","type":"IDEA","urlPath":"/idea/:boardId/:messageSubject/:messageId/edit","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TagPage","type":"COMMUNITY","urlPath":"/tag/:tagName","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"BlogBoardPage","type":"BLOG","urlPath":"/category/:categoryId/blog/:boardId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"OccasionMessagePage","type":"OCCASION\_TOPIC","urlPath":"/event/:boardId/:messageSubject/:messageId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ManageContentPage","type":"COMMUNITY","urlPath":"/managecontent","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ClosedMembershipNodeNonMembersPage","type":"GROUP\_HUB","urlPath":"/closedgroup/:groupHubId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CommunityPage","type":"COMMUNITY","urlPath":"/","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForumMessagePage","type":"FORUM\_TOPIC","urlPath":"/discussions/:boardId/:messageSubject/:messageId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"IdeaPostPage","type":"IDEA","urlPath":"/category/:categoryId/ideas/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1730819800000,"localOverride":null,"page":{"id":"CommunityHub.Page","type":"CUSTOM","urlPath":"/Directory","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"BlogMessagePage","type":"BLOG\_ARTICLE","urlPath":"/blog/:boardId/:messageSubject/:messageId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"RegistrationPage","type":"USER","urlPath":"/register","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"EditGroupHubPage","type":"GROUP\_HUB","urlPath":"/group/:groupHubId/edit","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForumEditPage","type":"FORUM","urlPath":"/discussions/:boardId/:messageSubject/:messageId/edit","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ResetPasswordPage","type":"USER","urlPath":"/resetpassword/:userId/:resetPasswordToken","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1730819800000,"localOverride":null,"page":{"id":"AllBlogs.Page","type":"CUSTOM","urlPath":"/blogs","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TkbMessagePage","type":"TKB\_ARTICLE","urlPath":"/kb/:boardId/:messageSubject/:messageId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"BlogEditPage","type":"BLOG","urlPath":"/blog/:boardId/:messageSubject/:messageId/edit","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ManageUsersPage","type":"USER","urlPath":"/users/manage/:tab?/:manageUsersTab?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForumReplyPage","type":"FORUM\_REPLY","urlPath":"/discussions/:boardId/:messageSubject/:messageId/replies/:replyId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"PrivacyPolicyPage","type":"COMMUNITY","urlPath":"/privacypolicy","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"NotificationPage","type":"COMMUNITY","urlPath":"/notifications","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"UserPage","type":"USER","urlPath":"/users/:login/:userId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"HealthCheckPage","type":"COMMUNITY","urlPath":"/health","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"OccasionReplyPage","type":"OCCASION\_REPLY","urlPath":"/event/:boardId/:messageSubject/:messageId/comments/:replyId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ManageMembersPage","type":"GROUP\_HUB","urlPath":"/group/:groupHubId/manage/:tab?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"SearchResultsPage","type":"COMMUNITY","urlPath":"/search","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"BlogReplyPage","type":"BLOG\_REPLY","urlPath":"/blog/:boardId/:messageSubject/:messageId/replies/:replyId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"GroupHubPage","type":"GROUP\_HUB","urlPath":"/group/:groupHubId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TermsOfServicePage","type":"COMMUNITY","urlPath":"/termsofservice","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"CategoryPage","type":"CATEGORY","urlPath":"/category/:categoryId","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"ForumViewAllTopicsPage","type":"FORUM","urlPath":"/category/:categoryId/discussions/:boardId/all-topics/(/:after\|/:before)?","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"TkbPostPage","type":"TKB","urlPath":"/category/:categoryId/kbs/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"},{"lastUpdatedTime":1763103179316,"localOverride":null,"page":{"id":"GroupHubPostPage","type":"GROUP\_HUB","urlPath":"/group/:groupHubId/:boardId/create","\_\_typename":"PageDescriptor"},"\_\_typename":"PageResource"}\],"localOverride":false},"CachedAsset:text:en\_US-components/context/AppContext/AppContextProvider-0":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/context/AppContext/AppContextProvider-0","value":{"noCommunity":"Cannot find community","noUser":"Cannot find current user","noNode":"Cannot find node with id {nodeId}","noMessage":"Cannot find message with id {messageId}","userBanned":"We're sorry, but you have been banned from using this site.","userBannedReason":"You have been banned for the following reason: {reason}"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/common/Loading/LoadingDot-0":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/common/Loading/LoadingDot-0","value":{"title":"Loading..."},"localOverride":false},"AssociatedImage:{\\"url\\":\\"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/cmstNC05WEo0blc\\"}":{"\_\_typename":"AssociatedImage","url":"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/cmstNC05WEo0blc","height":512,"width":512,"mimeType":"image/png"},"Rank:rank:4":{"\_\_typename":"Rank","id":"rank:4","position":2,"name":"Microsoft","color":"333333","icon":{"\_\_ref":"AssociatedImage:{\\"url\\":\\"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/cmstNC05WEo0blc\\"}"},"rankStyle":"OUTLINE"},"User:user:229334":{"\_\_typename":"User","id":"user:229334","uid":229334,"login":"ShobhitSahay","deleted":false,"avatar":{"\_\_typename":"UserAvatar","url":"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/dS0yMjkzMzQtMzI4NzY1aUVCQTY3QzRBNDMyNTZERTk"},"rank":{"\_\_ref":"Rank:rank:4"},"email":"","messagesCount":34,"biography":null,"topicsCount":32,"kudosReceivedCount":97,"kudosGivenCount":1,"kudosWeight":1,"registrationData":{"\_\_typename":"RegistrationData","status":null,"registrationTime":"2018-10-17T09:14:34.109-07:00","confirmEmailStatus":null},"followersCount":null,"solutionsCount":0},"Category:category:microsoft-entra":{"\_\_typename":"Category","id":"category:microsoft-entra","entityType":"CATEGORY","displayId":"microsoft-entra","nodeType":"category","depth":4,"title":"Microsoft Entra","shortTitle":"Microsoft Entra","parent":{"\_\_ref":"Category:category:microsoft-security"}},"Category:category:top":{"\_\_typename":"Category","id":"category:top","entityType":"CATEGORY","displayId":"top","nodeType":"category","depth":0,"title":"Top","shortTitle":"Top"},"Category:category:communities":{"\_\_typename":"Category","id":"category:communities","entityType":"CATEGORY","displayId":"communities","nodeType":"category","depth":1,"parent":{"\_\_ref":"Category:category:top"},"title":"Communities","shortTitle":"Communities"},"Category:category:products-services":{"\_\_typename":"Category","id":"category:products-services","entityType":"CATEGORY","displayId":"products-services","nodeType":"category","depth":2,"parent":{"\_\_ref":"Category:category:communities"},"title":"Products","shortTitle":"Products"},"Category:category:microsoft-security":{"\_\_typename":"Category","id":"category:microsoft-security","entityType":"CATEGORY","displayId":"microsoft-security","nodeType":"category","depth":3,"parent":{"\_\_ref":"Category:category:products-services"},"title":"Microsoft Security","shortTitle":"Microsoft Security","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Blog:board:microsoft-entra-blog":{"\_\_typename":"Blog","id":"board:microsoft-entra-blog","entityType":"BLOG","displayId":"microsoft-entra-blog","nodeType":"board","depth":5,"conversationStyle":"BLOG","repliesProperties":{"\_\_typename":"RepliesProperties","sortOrder":"REVERSE\_PUBLISH\_TIME","repliesFormat":"threaded"},"tagProperties":{"\_\_typename":"TagNodeProperties","tagsEnabled":{"\_\_typename":"PolicyResult","failureReason":null}},"requireTags":true,"tagType":"PRESET\_ONLY","description":"Stay informed on how to secure access for employees, customers, and non-human identities, from anywhere, to multicloud and on-premises resources, with comprehensive identity and network access solutions powered by AI.","title":"Microsoft Entra Blog","shortTitle":"Microsoft Entra Blog","parent":{"\_\_ref":"Category:category:microsoft-entra"},"ancestors":{"\_\_typename":"CoreNodeConnection","edges":\[{"\_\_typename":"CoreNodeEdge","node":{"\_\_ref":"Community:community:gxcuf89792"}},{"\_\_typename":"CoreNodeEdge","node":{"\_\_ref":"Category:category:communities"}},{"\_\_typename":"CoreNodeEdge","node":{"\_\_ref":"Category:category:products-services"}},{"\_\_typename":"CoreNodeEdge","node":{"\_\_ref":"Category:category:microsoft-security"}},{"\_\_typename":"CoreNodeEdge","node":{"\_\_ref":"Category:category:microsoft-entra"}}\]},"userContext":{"\_\_typename":"NodeUserContext","canAddAttachments":false,"canUpdateNode":false,"canPostMessages":false,"isSubscribed":false},"theme":{"\_\_ref":"Theme:customTheme1"},"boardPolicies":{"\_\_typename":"BoardPolicies","canViewSpamDashBoard":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.feature.moderation\_spam.action.access\_spam\_quarantine.allowed.accessDenied","key":"error.lithium.policies.feature.moderation\_spam.action.access\_spam\_quarantine.allowed.accessDenied","args":\[\]}},"canArchiveMessage":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.content\_archivals.enable\_content\_archival\_settings.accessDenied","key":"error.lithium.policies.content\_archivals.enable\_content\_archival\_settings.accessDenied","args":\[\]}},"canPublishArticleOnCreate":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.forums.policy\_can\_publish\_on\_create\_workflow\_action.accessDenied","key":"error.lithium.policies.forums.policy\_can\_publish\_on\_create\_workflow\_action.accessDenied","args":\[\]}}},"linkProperties":{"\_\_typename":"LinkProperties","isExternalLinkWarningEnabled":false}},"BlogTopicMessage:message:4253152":{"\_\_typename":"BlogTopicMessage","uid":4253152,"subject":"What's new in Microsoft Entra - November 2024","id":"message:4253152","entityType":"BLOG\_ARTICLE","eventPath":"category:microsoft-entra/category:microsoft-security/category:products-services/category:communities/community:gxcuf89792board:microsoft-entra-blog/message:4253152","revisionNum":5,"repliesCount":0,"author":{"\_\_ref":"User:user:229334"},"depth":0,"hasGivenKudo":false,"board":{"\_\_ref":"Blog:board:microsoft-entra-blog"},"conversation":{"\_\_ref":"Conversation:conversation:4253152"},"messagePolicies":{"\_\_typename":"MessagePolicies","canPublishArticleOnEdit":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.forums.policy\_can\_publish\_on\_edit\_workflow\_action.accessDenied","key":"error.lithium.policies.forums.policy\_can\_publish\_on\_edit\_workflow\_action.accessDenied","args":\[\]}},"canModerateSpamMessage":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.feature.moderation\_spam.action.moderate\_entity.allowed.accessDenied","key":"error.lithium.policies.feature.moderation\_spam.action.moderate\_entity.allowed.accessDenied","args":\[\]}},"canReply":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.forums.action.message.reply\_to\_entity.allow.accessDenied","key":"error.lithium.policies.forums.action.message.reply\_to\_entity.allow.accessDenied","args":\[\]}},"canAcceptSolution":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.accepted\_solutions.action\_allow.message.mark\_as\_accepted\_solution.accessDenied","key":"error.lithium.policies.accepted\_solutions.action\_allow.message.mark\_as\_accepted\_solution.accessDenied","args":\[\]}},"canRejectSolution":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.accepted\_solutions.action\_allow.message.unmark\_as\_accepted\_solution.accessDenied","key":"error.lithium.policies.accepted\_solutions.action\_allow.message.unmark\_as\_accepted\_solution.accessDenied","args":\[\]}},"canTag":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.labels.action.labelableentity.set\_labels.allow.accessDenied","key":"error.lithium.policies.labels.action.labelableentity.set\_labels.allow.accessDenied","args":\[\]}},"canEdit":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.forums.action\_allow.edit\_message.accessDenied","key":"error.lithium.policies.forums.action\_allow.edit\_message.accessDenied","args":\[\]}},"canKudo":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.kudos.action.entity.give\_kudos.allow.accessDenied","key":"error.lithium.policies.kudos.action.entity.give\_kudos.allow.accessDenied","args":\[\]}}},"contentWorkflow":{"\_\_typename":"ContentWorkflow","state":"PUBLISH","scheduledPublishTime":null,"scheduledTimezone":null,"userContext":{"\_\_typename":"MessageWorkflowContext","canSubmitForReview":null,"canEdit":false,"canRecall":null,"canSubmitForPublication":null,"canReturnToAuthor":null,"canPublish":null,"canReturnToReview":null,"canSchedule":false},"shortScheduledTimezone":null},"readOnly":false,"editFrozen":false,"showMoveIndicator":false,"moderationData":{"\_\_ref":"ModerationData:moderation\_data:4253152"},"teaser":"

Learn about the latest features and change announcements across Microsoft Entra.

","body":"

The identity security landscape is advancing at an unprecedented pace. As global events and rapidly evolving AI reshape the cybersecurity environment, maintaining security has become more critical than ever. To address the escalating scale and impact of cyberattacks, Microsoft introduced the [Secure Future Initiative (SFI)](\"https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative?msockid=31a0906fdeb0658912808276df9c6461\"), a cohesive initiative that harnesses Microsoft’s full capabilities to enhance cybersecurity across our organization and products. This initiative reflects both internal insights and invaluable feedback from customers, governments, and partners, guiding us to focus on the most meaningful ways to shape the future of security.

\\n

At [Microsoft Ignite](\"https://ignite.microsoft.com/en-US/home\") last month, we announced several key updates to stay ahead of the evolving threat landscape and secure access in the AI era, including:

\\n

\\n- **Security Copilot in Microsoft Entra:** Expanding the public preview to embed Security Copilot directly into the Microsoft Entra admin center, enabling easy access to identity insights within the admin experience.\\n
- **Enhancements in Microsoft Entra Private Access**: Introducing new capabilities like Quick Access Policies, App Discovery, Private Domain Name System (DNS), and Network Connectors.\\n
- **Advancements in Microsoft Entra Internet Access:** Adding support for Continuous Access Evaluation (CAE) and Transport Layer Security (TLS) inspection.\\n
- **Real-time password spray detection** in Microsoft Entra ID Protection.\\n
- **Device-bound passkey support** in Microsoft Authenticator for iOS and Android.\\n
- **Native authentication** in Microsoft Entra External ID.\\n
- **What’s new** in Microsoft Entra experience and **Health monitoring**.\\n

\\n

For a deeper dive into these updates, read the blog, ‘ [Ignite: AI and SASE innovations in Microsoft Entra](\"https://techcommunity.microsoft.com/blog/identity/ignite-ai-and-sase-innovations-in-microsoft-entra/2747278\")’ on the Microsoft Community Hub.

\\n

And today, we’re sharing security improvements and innovations across Microsoft Entra from October to November 2024, organized by product for easier navigation.

\\n

To learn more, watch the video What’s new in Microsoft Entra for a quick overview of product updates, and explore the [What’s new](\"https://aka.ms/entra/whatsnew\") blade in the Microsoft Entra Admin Center for detailed insights.

\\n\\n\\n

### Microsoft Entra ID

\\n

_New releases_

\\n

\\n- [Dynamic Administrative Units](\"https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/admin-units-members-dynamic\")\\n
- [Microsoft Entra Health Monitoring, Health Metrics Feature](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-microsoft-entra-health\")\\n
- [Log analytics sign-in logs schema is in parity with MSGraph schema](\"https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs\")\\n

\\n

_Change announcements_

\\n

#### Security improvements

\\n

**Update to security defaults**

\\n

_\[Action may be required\]_

\\n

In line with Microsoft's [Secure Future Initiative](\"https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative\"), we’re [**removing the option to skip multifactor authentication (MFA) registration for 14 days when security defaults are enabled**](\"https://techcommunity.microsoft.com/blog/identity/update-to-security-defaults/4044868\"). All users will be required to register for MFA on their first login after security defaults are turned on. This change affects newly created tenants starting on December 2, 2024 and will be rolled out to existing tenants starting in January 2025.

\\n

**Enablement of passkeys in Authenticator for passkey (FIDO2) organizations with no key restrictions**

\\n

_\[Action may be required\]_

\\n

Starting mid-January 2025, after general availability of passkeys in Microsoft Authenticator, **organizations with the Passkey (FIDO2) authentication methods policy enabled without key restrictions will be enabled for passkeys in Microsoft Authenticator in addition to FIDO2 security keys**. In Security Info, users will have the option to add Passkey in Microsoft Authenticator as an authentication method. Additionally, when Conditional Access authentication strengths policy enforces passkey authentication, users without a passkey will be prompted to register a passkey in Microsoft Authenticator. Organizations that prefer not to enable this change should enable key restrictions in the Passkey (FIDO2) authentication methods policy. Click [here](\"https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-authenticator-passkey\") to learn more.

\\n

**Encrypted access tokens for Microsoft APIs**

\\n

_\[Action may be required\]_

\\n

As of October 2024, Microsoft is gradually enabling encrypted access tokens across more of its APIs. This change alters the format of access tokens for Microsoft-owned APIs.

\\n

**Action required:** Client applications should treat access tokens as opaque strings, meaning they should not attempt to read, inspect, or parse them. Only the web APIs that are the intended recipients of the access tokens should be parsing and validating them.

\\n

**Why this matters:** If applications rely on specific token formats, such as expecting a URI in the ‘aud’ claim rather than a GUID, these assumptions may cause functionality issues as token formats change.

\\n

If your client application currently parses access tokens, please review and update your code in line with best practices outlined on the Microsoft Identity Platform [documentation](\"https://learn.microsoft.com/en-us/entra/identity-platform/identity-platform-integration-checklist\").

\\n

**Change in format for aud claim in access tokens for Microsoft Graph**

\\n

_\[Action may be required\]_

\\n

Considering our ongoing commitment to security, we’re making a minor change to tokens issued for Microsoft Graph after January 15, 2025.  In rare cases, this may cause impact to applications  _if_ the client application is parsing the access token and expecting a specific format of the [_aud_ claim](\"https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference#payload-claims\").

\\n

As described in [documentation](\"https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens\"), access tokens should be parsed and validated only by the resource API, and client applications should treat the access token as an opaque string to avoid impact from this or future changes.

\\n

**Ensure the right people can continue to access security advisories in Azure Service Health**

\\n

_\[Action may be required\]_

\\n

To ensure sensitive security advisories are only received by people with elevated permissions, we’re making [changes to role-based access control](\"https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access?branch=pr-en-us-255499\") (RBAC) in Azure Service Health beginning February 28, 2025. To make the change, we’ll:

\\n

\\n- Introduce a new version of the Resource Health API on February 28, 2025, which ensures security advisory events will only be accessible to privileged users.\\n
- Enable RBAC for security advisory events in the Azure portal on August 31, 2025.\\n
- Enable RBAC for security advisory events in Azure Resource Graph on September 15, 2025. \\n

\\n

These changes may impact you if you receive security advisories in one of the ways listed below.

\\n

#### Required action

\\n

**If you’re using the Azure portal:**

\\n

\\n- Review your [security RBAC assignments](\"https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access?branch=pr-en-us-255499\") before August 31, 2025 and make changes or additions as needed. \\n

\\n

**If you access events through Resource Health API:**

\\n

\\n- Update to the new Resource Health API before old versions are deprecated on September 15, 2025.\\n
- Use [FetchEventDetails](\"https://learn.microsoft.com/en-us/rest/api/resourcehealth/event/fetch-details-by-subscription-id-and-tracking-id?view=rest-resourcehealth-2024-02-01&tabs=HTTP\") to view sensitive security information going forward.  \\n

\\n

**If you’re using Azure Resource Graph:**

\\n

\\n- Review the [ServiceHealthResources properties](\"https://learn.microsoft.com/azure/service-health/resource-graph-samples?tabs=azure-cli\") that will require elevated access and make changes or additions before September 15, 2025. \\n

\\n

Visit [Microsoft Learn](\"https://learn.microsoft.com/azure/service-health/stay-informed-security\") to read more about these changes and stay informed about Azure security issues.

\\n

**Public preview refresh - Hardware OATH tokens**

\\n

_\[Action may be required\]_

\\n

On November 14, we launched a new version of the Hardware OATH tokens public preview. This update supports end-user self-assignment, activation, and delegated admin access. For more details, refer to the [public documentation](\"https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview\").

\\n

To take advantage of this update, create tokens using the [MS Graph API](\"https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-manage-oath-tokens\"). The new experience will run alongside the legacy version until its deprecation, which will be announced through ‘ [What's new in Microsoft Entra?’](\"https://aka.ms/entra/whatsnew\") and M365 Message Center posts.

\\n

To migrate now, remove tokens from the old system and recreate them in the new one using MS Graph. At General Availability, an MS Graph API will be available for per-user token migration without user disruption.

\\n

**Entra ID: Expansion of WhatsApp as an MFA one-time passcode delivery channel**

\\n

_\[Action may be required\]_

\\n

Starting December 2024, users in India and other countries may start receiving MFA text messages via WhatsApp. Only users that are enabled to receive MFA text messages as an authentication method and already have WhatsApp on their phone will get this experience. If a user with WhatsApp on their device is unreachable or doesn’t have internet connectivity, they will quickly fall back to the regular SMS channel. In addition, users receiving OTPs via WhatsApp for the first time will be notified of the change in behavior via SMS text message.

\\n

If you’re a Microsoft Entra workforce customer and currently leverage the text-message authentication method, we recommend you notify your helpdesk about this upcoming change. Additionally, if you don’t want your users to receive MFA text messages through WhatsApp, you may disable text messages as an authentication method in your organization. Please note that we highly encourage organizations to move to using more modern, secure methods like Microsoft Authenticator and passkeys in favor of telecom and messaging app methods. This feature update is available by default. Review our [phone authentication documentation](\"https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-phone-options\") to learn more.

\\n

This rollout will happen automatically with no admin action required. You may want to notify your users about this change and update any relevant documentation as appropriate.

\\n

#### Identity modernization

\\n

**Important update: Azure AD Graph retirement**

\\n

_\[Action may be required\]_

\\n

The [retirement of the Azure AD Graph API service](\"https://techcommunity.microsoft.com/t5/microsoft-entra-blog/june-2024-update-on-azure-ad-graph-api-retirement/ba-p/4094534\") began on September 2024 and will eventually impact both new and existing applications. We’re now completing the deployments of the first phase of Azure AD Graph retirement, and new applications will not be able to use Azure AD Graph APIs unless they’re configured for extended access. Microsoft Graph is the replacement for Azure AD Graph APIs, and we strongly recommend immediately migrating use of Azure AD Graph APIs to Microsoft Graph and limiting any further development using Azure AD Graph APIs.

\\n

**Timeline for incremental retirement of Azure AD Graph API service**

\\n

| | | |
| --- | --- | --- |
| \\n **Phase start date** \\n | \\n **Impact on existing apps** \\n | \\n **Impact on new apps** \\n |
| \\n September 1, 2024   \\n | \\n None.   \\n | \\n New apps are blocked from using Azure AD Graph APIs, unless the app is configured to allow extended Azure AD Graph access by setting [blockAzureAdGraphAccess](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors\") to false.   Any new apps must use Microsoft Graph   \\n |
| \\n February 1, 2025    \\n | \\n Application is unable make requests to Azure AD Graph APIs unless it is configured to allow extended Azure AD Graph access by setting [blockAzureAdGraphAccess](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors\") to false.     \\n |
| \\n July 1, 2025   \\n | \\n Azure AD Graph is fully retired. No Azure AD Graph API requests will function.   \\n |

\\n\\n

_Required action_

\\n

To avoid service disruptions, please follow [our instructions](\"https://aka.ms/AzureADGraphMigration\") to migrate applications to Microsoft Graph APIs.

\\n

**If you need to extend Azure AD Graph access for an app to July 2025**

\\n

If you have not fully completed app migrations to Microsoft Graph, you can extend this retirement. If you set the blockAzureADGraphAccess attribute to false in the application’s [authenticationBehaviors](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors%22%20/t%20%22_blank\") configuration, the application will be able to use Azure AD Graph APIs through June 30, 2025. Further documentation can be found [here](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors?tabs=http#allow-extended-azure-ad-graph-access-until-june-30-2025\").

\\n

New applications will receive a **403 error** when attempting to access Azure AD Graph APIs unless this setting is set to false. For all existing applications that will not complete migration to Microsoft Graph in 2024, plan to set this configuration now.

\\n

**If you need to find Applications in your tenant using Azure AD Graph APIs**

\\n

We’ve provided [two Entra recommendations](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/recommendation-migrate-to-microsoft-graph-api\") that show information about applications and service principals that are actively using Azure AD Graph APIs in your tenant. These new recommendations can support your efforts to identify and migrate the impacted applications and service principals to Microsoft Graph.

\\n

_References:_

\\n

\\n- [Migrate from Azure Active Directory (Azure AD) Graph to Microsoft Graph](\"https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-overview\")\\n
- [Azure AD Graph app migration planning checklist](\"https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-planning-checklist\")\\n
- [Azure AD Graph to Microsoft Graph migration FAQ](\"https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-faq\")\\n

\\n

**Important update: AzureAD and MSOnline PowerShell retirement**

\\n

_\[Action may be required\]_

\\n

As of March 30, 2024, the legacy Azure AD PowerShell, Azure AD PowerShell Preview, and MS Online modules [are deprecated](\"https://techcommunity.microsoft.com/t5/microsoft-entra-blog/important-update-deprecation-of-azure-ad-powershell-and-msonline/ba-p/4094536\"). These modules will **continue to function** through March 30, 2025, after which they will be retired and stop functioning. [Microsoft Graph PowerShell SDK](\"https://learn.microsoft.com/en-us/powershell/microsoftgraph/overview?view=graph-powershell-1.0\") is the replacement for these modules and you should migrate your scripts to Microsoft Graph PowerShell SDK as soon as possible.

\\n

To help you identify usage of Azure AD PowerShell in your tenant, you can use the [Entra Recommendation](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations\") titled **Migrate Service Principals from the retiring Azure AD Graph APIs to Microsoft Graph**. This recommendation will show vendor applications that are using Azure AD Graph APIs in your tenant, including AzureAD PowerShell. Microsoft Entra [Sign-In Logs](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins\") can also be used to identify logins made from MS Online and Azure AD PowerShell in your tenant. Sign-in events (interactive and non-interactive) with the application name **Azure Active Directory PowerShell** are made by MS Online and/or Azure AD PowerShell clients.

\\n

We’re making substantial new and future investments in the PowerShell experience for managing Microsoft Entra, with the public preview of the [Microsoft Entra PowerShell](\"https://aka.ms/EntraPSPreview\") module. This new module builds upon the Microsoft Graph PowerShell SDK and brings scenario-focused cmdlets. It’s fully interoperable with all cmdlets in the Microsoft Graph PowerShell SDK, enabling you to perform complex operations with simple, well-documented commands. The module also offers a backward compatibility option to simplify migration from the deprecated AzureAD Module.

\\n

**New free subscription rollout: Microsoft Entra ID Free**

\\n

_\[No action required\]_

\\n

Beginning on December 11, 2024, tenants created via signup for M365 products will include a new subscription labeled “Microsoft Entra ID Free.” This rollout will expand to cover all product signup flows by February 7, 2025.

\\n

For newly created tenants, this will appear in your list of billing subscriptions under “All Billing Subscriptions” in the Entra and Azure portals or on the “Subscriptions” page in the M365 Admin Center. This is a tenant-level subscription with no associated cost and requires no action.

\\n

In the future, this subscription will keep track of all new tenants created with the same billing account, allowing customers to maintain an inventory of all new tenants and demonstrate ownership of a tenant in case customers ever lose administrative access. For more information on what you can do right now to find all your tenants, please visit [https://aka.ms/TenantDiscoveryFAQ](\"https://aka.ms/TenantDiscoveryFAQ\").

\\n

#### Enhancing user experience

\\n

**Suggested access packages in My Access**

\\n

_\[No action is required\]_

\\n

As communicated [earlier](\"https://techcommunity.microsoft.com/blog/identity/whats-new-in-microsoft-entra---september-2024/4253153\"), we're excited to introduce a new **_Microsoft Entra ID Governance_** feature in [My Access](\"https://myaccess.microsoft.com/\"): a curated list of _suggested_ access packages. This will allow users to quickly view the most relevant access packages (based off their peers' access packages and previous requests) without scrolling through a long list.  We’ll deploy this to all **_Microsoft_ Entra ID Governance** customers as an opt-in preview by the end of December, with in-product messaging to highlight the change. You may want to update any relevant documentation to reflect the refreshed UX as appropriate.

\\n

### Microsoft Entra ID Governance

\\n

_New releases_

\\n

\\n- Microsoft [Entra Connect Sync Version 2.4.27.0 is now available](\"https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history#24270\")\\n

\\n

_Change announcements_

\\n

**Deprecation of Microsoft Identity Manager (MIM) hybrid reporting to Microsoft Entra audit log feature**

\\n

_\[Action may be required\]_

\\n

The [MIM hybrid reporting feature](\"https://learn.microsoft.com/en-us/microsoft-identity-manager/working-with-identity-manager-hybrid-reporting\"), introduced with Microsoft Identity Manager (MIM) 2016, is being deprecated. This feature allowed the MIM hybrid reporting agent to send event logs from the MIM service to Microsoft Entra, enabling reports for password reset using self-service password reset (SSPR) and self-service group management (SSGM) in the Microsoft Entra audit log.  This is replaced by using Azure Arc agent to send those event logs to [Azure Monitor](\"https://learn.microsoft.com/en-us/microsoft-identity-manager/mim-azure-monitor-reporting\"), as this allows more flexible reports.  As of November 2025, the cloud endpoints used by the MIM hybrid reporting agent will no longer be available, and customers should transition to Azure Monitor or similar.  Other MIM and Entra ID Connect Health capabilities are unaffected by this deprecation.

\\n

### Microsoft Entra External ID

\\n

_New releases_

\\n

\\n- [SMS as an MFA method in Microsoft Entra External ID](\"https://learn.microsoft.com/en-us/entra/external-id/customers/concept-multifactor-authentication-customers\")\\n

\\n

_Change announcements_

\\n

**Enhancements to Attribute Collection in Microsoft Entra External ID**

\\n

_\[No action is required\]_

\\n

Starting January 2025, we’re excited to announce an important update to the attribute collection page in Entra External ID. When users sign up, they will now see a persistent label next to each input field for both built-in and custom attributes. This enhancement serves two key purposes:

\\n

\\n- **Improved Accessibility:** The persistent labels will help ensure compliance with accessibility standards, making the sign-up process more user-friendly for all.\\n
- **Enhanced Context:** By clearly labeling each attribute collection field with the corresponding user attribute name, users will have better context, especially when values are pre-filled.\\n

\\n

### Microsoft Entra Private Access

\\n

_New releases_

\\n

\\n- [**Quick access policies**](\"https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-quick-access\")\\n

\\n\\n

_Best Regards,_

\\n

_Shobhit Sahay_

\\n\\n

**Add to Favorites: What’s New in Microsoft Entra**

\\n

Stay informed about Entra product updates and actionable insights with [What’s New in Microsoft Entra](\"https://aka.ms/entra/whatsnew\").  This new hub in the Microsoft Entra admin center offers you a centralized view of our roadmap and change announcements across the Microsoft Entra identity and network access portfolio.

\\n

**Learn more about Microsoft Entra**

\\n

Prevent identity attacks, ensure least privilege access, unify access controls, and improve the experience for users with comprehensive identity and network access solutions across on-premises and clouds.

\\n

\\n- ⁠ [Microsoft Entra News and Insights \| Microsoft Security Blog](\"https://www.microsoft.com/en-us/security/blog/products/microsoft-entra/\")\\n
- ⁠ [⁠Microsoft Entra blog \| Tech Community](\"https://techcommunity.microsoft.com/t5/microsoft-entra-blog/bg-p/Identity\")\\n
- ⁠ [Microsoft Entra documentation \| Microsoft Learn](\"https://learn.microsoft.com/en-us/entra/\")\\n
- [Microsoft Entra discussions \| Microsoft Community](\"https://techcommunity.microsoft.com/t5/microsoft-entra/bd-p/Azure-Active-Directory\")\\n

","body@stringLength":"29898","rawBody":"

The identity security landscape is advancing at an unprecedented pace. As global events and rapidly evolving AI reshape the cybersecurity environment, maintaining security has become more critical than ever. To address the escalating scale and impact of cyberattacks, Microsoft introduced the [Secure Future Initiative (SFI)](\"https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative?msockid=31a0906fdeb0658912808276df9c6461\"), a cohesive initiative that harnesses Microsoft’s full capabilities to enhance cybersecurity across our organization and products. This initiative reflects both internal insights and invaluable feedback from customers, governments, and partners, guiding us to focus on the most meaningful ways to shape the future of security.

\\n

At [Microsoft Ignite](\"https://ignite.microsoft.com/en-US/home\") last month, we announced several key updates to stay ahead of the evolving threat landscape and secure access in the AI era, including:

\\n

\\n- **Security Copilot in Microsoft Entra:** Expanding the public preview to embed Security Copilot directly into the Microsoft Entra admin center, enabling easy access to identity insights within the admin experience.\\n
- **Enhancements in Microsoft Entra Private Access**: Introducing new capabilities like Quick Access Policies, App Discovery, Private Domain Name System (DNS), and Network Connectors.\\n
- **Advancements in Microsoft Entra Internet Access:** Adding support for Continuous Access Evaluation (CAE) and Transport Layer Security (TLS) inspection.\\n
- **Real-time password spray detection** in Microsoft Entra ID Protection.\\n
- **Device-bound passkey support** in Microsoft Authenticator for iOS and Android.\\n
- **Native authentication** in Microsoft Entra External ID.\\n
- **What’s new** in Microsoft Entra experience and **Health monitoring**.\\n

\\n

For a deeper dive into these updates, read the blog, ‘ [Ignite: AI and SASE innovations in Microsoft Entra](\"https://techcommunity.microsoft.com/blog/identity/ignite-ai-and-sase-innovations-in-microsoft-entra/2747278\")’ on the Microsoft Community Hub.

\\n

And today, we’re sharing security improvements and innovations across Microsoft Entra from October to November 2024, organized by product for easier navigation.

\\n

To learn more, watch the video What’s new in Microsoft Entra for a quick overview of product updates, and explore the [What’s new](\"https://aka.ms/entra/whatsnew\") blade in the Microsoft Entra Admin Center for detailed insights.

\\n\\n\\n

### Microsoft Entra ID

\\n

_New releases_

\\n

\\n- [Dynamic Administrative Units](\"https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/admin-units-members-dynamic\")\\n
- [Microsoft Entra Health Monitoring, Health Metrics Feature](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-microsoft-entra-health\")\\n
- [Log analytics sign-in logs schema is in parity with MSGraph schema](\"https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs\")\\n

\\n

_Change announcements_

\\n

#### Security improvements

\\n

**Update to security defaults**

\\n

_\[Action may be required\]_

\\n

In line with Microsoft's [Secure Future Initiative](\"https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative\"), we’re [**removing the option to skip multifactor authentication (MFA) registration for 14 days when security defaults are enabled**](\"https://techcommunity.microsoft.com/blog/identity/update-to-security-defaults/4044868\"). All users will be required to register for MFA on their first login after security defaults are turned on. This change affects newly created tenants starting on December 2, 2024 and will be rolled out to existing tenants starting in January 2025.

\\n

**Enablement of passkeys in Authenticator for passkey (FIDO2) organizations with no key restrictions**

\\n

_\[Action may be required\]_

\\n

Starting mid-January 2025, after general availability of passkeys in Microsoft Authenticator, **organizations with the Passkey (FIDO2) authentication methods policy enabled without key restrictions will be enabled for passkeys in Microsoft Authenticator in addition to FIDO2 security keys**. In Security Info, users will have the option to add Passkey in Microsoft Authenticator as an authentication method. Additionally, when Conditional Access authentication strengths policy enforces passkey authentication, users without a passkey will be prompted to register a passkey in Microsoft Authenticator. Organizations that prefer not to enable this change should enable key restrictions in the Passkey (FIDO2) authentication methods policy. Click [here](\"https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-authenticator-passkey\") to learn more.

\\n

**Encrypted access tokens for Microsoft APIs**

\\n

_\[Action may be required\]_

\\n

As of October 2024, Microsoft is gradually enabling encrypted access tokens across more of its APIs. This change alters the format of access tokens for Microsoft-owned APIs.

\\n

**Action required:** Client applications should treat access tokens as opaque strings, meaning they should not attempt to read, inspect, or parse them. Only the web APIs that are the intended recipients of the access tokens should be parsing and validating them.

\\n

**Why this matters:** If applications rely on specific token formats, such as expecting a URI in the ‘aud’ claim rather than a GUID, these assumptions may cause functionality issues as token formats change.

\\n

If your client application currently parses access tokens, please review and update your code in line with best practices outlined on the Microsoft Identity Platform [documentation](\"https://learn.microsoft.com/en-us/entra/identity-platform/identity-platform-integration-checklist\").

\\n

**Change in format for aud claim in access tokens for Microsoft Graph**

\\n

_\[Action may be required\]_

\\n

Considering our ongoing commitment to security, we’re making a minor change to tokens issued for Microsoft Graph after January 15, 2025.  In rare cases, this may cause impact to applications  _if_ the client application is parsing the access token and expecting a specific format of the [_aud_ claim](\"https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference#payload-claims\").

\\n

As described in [documentation](\"https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens\"), access tokens should be parsed and validated only by the resource API, and client applications should treat the access token as an opaque string to avoid impact from this or future changes.

\\n

**Ensure the right people can continue to access security advisories in Azure Service Health**

\\n

_\[Action may be required\]_

\\n

To ensure sensitive security advisories are only received by people with elevated permissions, we’re making [changes to role-based access control](\"https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access?branch=pr-en-us-255499\") (RBAC) in Azure Service Health beginning February 28, 2025. To make the change, we’ll:

\\n

\\n- Introduce a new version of the Resource Health API on February 28, 2025, which ensures security advisory events will only be accessible to privileged users.\\n
- Enable RBAC for security advisory events in the Azure portal on August 31, 2025.\\n
- Enable RBAC for security advisory events in Azure Resource Graph on September 15, 2025. \\n

\\n

These changes may impact you if you receive security advisories in one of the ways listed below.

\\n

#### Required action

\\n

**If you’re using the Azure portal:**

\\n

\\n- Review your [security RBAC assignments](\"https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access?branch=pr-en-us-255499\") before August 31, 2025 and make changes or additions as needed. \\n

\\n

**If you access events through Resource Health API:**

\\n

\\n- Update to the new Resource Health API before old versions are deprecated on September 15, 2025.\\n
- Use [FetchEventDetails](\"https://learn.microsoft.com/en-us/rest/api/resourcehealth/event/fetch-details-by-subscription-id-and-tracking-id?view=rest-resourcehealth-2024-02-01&tabs=HTTP\") to view sensitive security information going forward.  \\n

\\n

**If you’re using Azure Resource Graph:**

\\n

\\n- Review the [ServiceHealthResources properties](\"https://learn.microsoft.com/azure/service-health/resource-graph-samples?tabs=azure-cli\") that will require elevated access and make changes or additions before September 15, 2025. \\n

\\n

Visit [Microsoft Learn](\"https://learn.microsoft.com/azure/service-health/stay-informed-security\") to read more about these changes and stay informed about Azure security issues.

\\n

**Public preview refresh - Hardware OATH tokens**

\\n

_\[Action may be required\]_

\\n

On November 14, we launched a new version of the Hardware OATH tokens public preview. This update supports end-user self-assignment, activation, and delegated admin access. For more details, refer to the [public documentation](\"https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview\").

\\n

To take advantage of this update, create tokens using the [MS Graph API](\"https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-manage-oath-tokens\"). The new experience will run alongside the legacy version until its deprecation, which will be announced through ‘ [What's new in Microsoft Entra?’](\"https://aka.ms/entra/whatsnew\") and M365 Message Center posts.

\\n

To migrate now, remove tokens from the old system and recreate them in the new one using MS Graph. At General Availability, an MS Graph API will be available for per-user token migration without user disruption.

\\n

**Entra ID: Expansion of WhatsApp as an MFA one-time passcode delivery channel**

\\n

_\[Action may be required\]_

\\n

Starting December 2024, users in India and other countries may start receiving MFA text messages via WhatsApp. Only users that are enabled to receive MFA text messages as an authentication method and already have WhatsApp on their phone will get this experience. If a user with WhatsApp on their device is unreachable or doesn’t have internet connectivity, they will quickly fall back to the regular SMS channel. In addition, users receiving OTPs via WhatsApp for the first time will be notified of the change in behavior via SMS text message.

\\n

If you’re a Microsoft Entra workforce customer and currently leverage the text-message authentication method, we recommend you notify your helpdesk about this upcoming change. Additionally, if you don’t want your users to receive MFA text messages through WhatsApp, you may disable text messages as an authentication method in your organization. Please note that we highly encourage organizations to move to using more modern, secure methods like Microsoft Authenticator and passkeys in favor of telecom and messaging app methods. This feature update is available by default. Review our [phone authentication documentation](\"https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-phone-options\") to learn more.

\\n

This rollout will happen automatically with no admin action required. You may want to notify your users about this change and update any relevant documentation as appropriate.

\\n

#### Identity modernization

\\n

**Important update: Azure AD Graph retirement**

\\n

_\[Action may be required\]_

\\n

The [retirement of the Azure AD Graph API service](\"https://techcommunity.microsoft.com/t5/microsoft-entra-blog/june-2024-update-on-azure-ad-graph-api-retirement/ba-p/4094534\") began on September 2024 and will eventually impact both new and existing applications. We’re now completing the deployments of the first phase of Azure AD Graph retirement, and new applications will not be able to use Azure AD Graph APIs unless they’re configured for extended access. Microsoft Graph is the replacement for Azure AD Graph APIs, and we strongly recommend immediately migrating use of Azure AD Graph APIs to Microsoft Graph and limiting any further development using Azure AD Graph APIs.

\\n

**Timeline for incremental retirement of Azure AD Graph API service**

\\n

\\n

**Phase start date**

\\n\\n

**Impact on existing apps**

\\n\\n

**Impact on new apps**

\\n\\n

September 1, 2024

\\n\\n

None.

\\n\\n

New apps are blocked from using Azure AD Graph APIs, unless the app is configured to allow extended Azure AD Graph access by setting [blockAzureAdGraphAccess](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors\") to false.   Any new apps must use Microsoft Graph

\\n\\n

February 1, 2025

\\n\\n

Application is unable make requests to Azure AD Graph APIs unless it is configured to allow extended Azure AD Graph access by setting [blockAzureAdGraphAccess](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors\") to false.

\\n\\n

July 1, 2025

\\n\\n

Azure AD Graph is fully retired. No Azure AD Graph API requests will function.

\\n

\\n\\n

_Required action_

\\n

To avoid service disruptions, please follow [our instructions](\"https://aka.ms/AzureADGraphMigration\") to migrate applications to Microsoft Graph APIs.

\\n

**If you need to extend Azure AD Graph access for an app to July 2025**

\\n

If you have not fully completed app migrations to Microsoft Graph, you can extend this retirement. If you set the blockAzureADGraphAccess attribute to false in the application’s [authenticationBehaviors](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors%22%20/t%20%22_blank\") configuration, the application will be able to use Azure AD Graph APIs through June 30, 2025. Further documentation can be found [here](\"https://learn.microsoft.com/en-us/graph/applications-authenticationbehaviors?tabs=http#allow-extended-azure-ad-graph-access-until-june-30-2025\").

\\n

New applications will receive a **403 error** when attempting to access Azure AD Graph APIs unless this setting is set to false. For all existing applications that will not complete migration to Microsoft Graph in 2024, plan to set this configuration now.

\\n

**If you need to find Applications in your tenant using Azure AD Graph APIs**

\\n

We’ve provided [two Entra recommendations](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/recommendation-migrate-to-microsoft-graph-api\") that show information about applications and service principals that are actively using Azure AD Graph APIs in your tenant. These new recommendations can support your efforts to identify and migrate the impacted applications and service principals to Microsoft Graph.

\\n

_References:_

\\n

\\n- [Migrate from Azure Active Directory (Azure AD) Graph to Microsoft Graph](\"https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-overview\")\\n
- [Azure AD Graph app migration planning checklist](\"https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-planning-checklist\")\\n
- [Azure AD Graph to Microsoft Graph migration FAQ](\"https://learn.microsoft.com/en-us/graph/migrate-azure-ad-graph-faq\")\\n

\\n

**Important update: AzureAD and MSOnline PowerShell retirement**

\\n

_\[Action may be required\]_

\\n

As of March 30, 2024, the legacy Azure AD PowerShell, Azure AD PowerShell Preview, and MS Online modules [are deprecated](\"https://techcommunity.microsoft.com/t5/microsoft-entra-blog/important-update-deprecation-of-azure-ad-powershell-and-msonline/ba-p/4094536\"). These modules will **continue to function** through March 30, 2025, after which they will be retired and stop functioning. [Microsoft Graph PowerShell SDK](\"https://learn.microsoft.com/en-us/powershell/microsoftgraph/overview?view=graph-powershell-1.0\") is the replacement for these modules and you should migrate your scripts to Microsoft Graph PowerShell SDK as soon as possible.

\\n

To help you identify usage of Azure AD PowerShell in your tenant, you can use the [Entra Recommendation](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations\") titled **Migrate Service Principals from the retiring Azure AD Graph APIs to Microsoft Graph**. This recommendation will show vendor applications that are using Azure AD Graph APIs in your tenant, including AzureAD PowerShell. Microsoft Entra [Sign-In Logs](\"https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins\") can also be used to identify logins made from MS Online and Azure AD PowerShell in your tenant. Sign-in events (interactive and non-interactive) with the application name **Azure Active Directory PowerShell** are made by MS Online and/or Azure AD PowerShell clients.

\\n

We’re making substantial new and future investments in the PowerShell experience for managing Microsoft Entra, with the public preview of the [Microsoft Entra PowerShell](\"https://aka.ms/EntraPSPreview\") module. This new module builds upon the Microsoft Graph PowerShell SDK and brings scenario-focused cmdlets. It’s fully interoperable with all cmdlets in the Microsoft Graph PowerShell SDK, enabling you to perform complex operations with simple, well-documented commands. The module also offers a backward compatibility option to simplify migration from the deprecated AzureAD Module.

\\n

**New free subscription rollout: Microsoft Entra ID Free**

\\n

_\[No action required\]_

\\n

Beginning on December 11, 2024, tenants created via signup for M365 products will include a new subscription labeled “Microsoft Entra ID Free.” This rollout will expand to cover all product signup flows by February 7, 2025.

\\n

For newly created tenants, this will appear in your list of billing subscriptions under “All Billing Subscriptions” in the Entra and Azure portals or on the “Subscriptions” page in the M365 Admin Center. This is a tenant-level subscription with no associated cost and requires no action.

\\n

In the future, this subscription will keep track of all new tenants created with the same billing account, allowing customers to maintain an inventory of all new tenants and demonstrate ownership of a tenant in case customers ever lose administrative access. For more information on what you can do right now to find all your tenants, please visit [https://aka.ms/TenantDiscoveryFAQ](\"https://aka.ms/TenantDiscoveryFAQ\").

\\n

#### Enhancing user experience

\\n

**Suggested access packages in My Access**

\\n

_\[No action is required\]_

\\n

As communicated [earlier](\"https://techcommunity.microsoft.com/blog/identity/whats-new-in-microsoft-entra---september-2024/4253153\"), we're excited to introduce a new **_Microsoft Entra ID Governance_** feature in [My Access](\"https://myaccess.microsoft.com/\"): a curated list of _suggested_ access packages. This will allow users to quickly view the most relevant access packages (based off their peers' access packages and previous requests) without scrolling through a long list.  We’ll deploy this to all **_Microsoft_ Entra ID Governance** customers as an opt-in preview by the end of December, with in-product messaging to highlight the change. You may want to update any relevant documentation to reflect the refreshed UX as appropriate.

\\n

### Microsoft Entra ID Governance

\\n

_New releases_

\\n

\\n- Microsoft [Entra Connect Sync Version 2.4.27.0 is now available](\"https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history#24270\")\\n

\\n

_Change announcements_

\\n

**Deprecation of Microsoft Identity Manager (MIM) hybrid reporting to Microsoft Entra audit log feature**

\\n

_\[Action may be required\]_

\\n

The [MIM hybrid reporting feature](\"https://learn.microsoft.com/en-us/microsoft-identity-manager/working-with-identity-manager-hybrid-reporting\"), introduced with Microsoft Identity Manager (MIM) 2016, is being deprecated. This feature allowed the MIM hybrid reporting agent to send event logs from the MIM service to Microsoft Entra, enabling reports for password reset using self-service password reset (SSPR) and self-service group management (SSGM) in the Microsoft Entra audit log.  This is replaced by using Azure Arc agent to send those event logs to [Azure Monitor](\"https://learn.microsoft.com/en-us/microsoft-identity-manager/mim-azure-monitor-reporting\"), as this allows more flexible reports.  As of November 2025, the cloud endpoints used by the MIM hybrid reporting agent will no longer be available, and customers should transition to Azure Monitor or similar.  Other MIM and Entra ID Connect Health capabilities are unaffected by this deprecation.

\\n

### Microsoft Entra External ID

\\n

_New releases_

\\n

\\n- [SMS as an MFA method in Microsoft Entra External ID](\"https://learn.microsoft.com/en-us/entra/external-id/customers/concept-multifactor-authentication-customers\")\\n

\\n

_Change announcements_

\\n

**Enhancements to Attribute Collection in Microsoft Entra External ID**

\\n

_\[No action is required\]_

\\n

Starting January 2025, we’re excited to announce an important update to the attribute collection page in Entra External ID. When users sign up, they will now see a persistent label next to each input field for both built-in and custom attributes. This enhancement serves two key purposes:

\\n

\\n- **Improved Accessibility:** The persistent labels will help ensure compliance with accessibility standards, making the sign-up process more user-friendly for all.\\n
- **Enhanced Context:** By clearly labeling each attribute collection field with the corresponding user attribute name, users will have better context, especially when values are pre-filled.\\n

\\n

### Microsoft Entra Private Access

\\n

_New releases_

\\n

\\n- [**Quick access policies**](\"https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-quick-access\")\\n

\\n\\n

_Best Regards,_

\\n

_Shobhit Sahay_

\\n\\n

**Add to Favorites: What’s New in Microsoft Entra**

\\n

Stay informed about Entra product updates and actionable insights with [What’s New in Microsoft Entra](\"https://aka.ms/entra/whatsnew\").  This new hub in the Microsoft Entra admin center offers you a centralized view of our roadmap and change announcements across the Microsoft Entra identity and network access portfolio.

\\n

**Learn more about Microsoft Entra**

\\n

Prevent identity attacks, ensure least privilege access, unify access controls, and improve the experience for users with comprehensive identity and network access solutions across on-premises and clouds.

\\n

\\n- ⁠ [Microsoft Entra News and Insights \| Microsoft Security Blog](\"https://www.microsoft.com/en-us/security/blog/products/microsoft-entra/\")\\n
- ⁠ [⁠Microsoft Entra blog \| Tech Community](\"https://techcommunity.microsoft.com/t5/microsoft-entra-blog/bg-p/Identity\")\\n
- ⁠ [Microsoft Entra documentation \| Microsoft Learn](\"https://learn.microsoft.com/en-us/entra/\")\\n
- [Microsoft Entra discussions \| Microsoft Community](\"https://techcommunity.microsoft.com/t5/microsoft-entra/bd-p/Azure-Active-Directory\")\\n

","kudosSumWeight":1,"postTime":"2024-12-06T09:00:00.016-08:00","images":{"\_\_typename":"AssociatedImageConnection","edges":\[{"\_\_typename":"AssociatedImageEdge","cursor":"MjUuOXwyLjF8b3wyNXxfTlZffDE","node":{"\_\_ref":"AssociatedImage:{\\"url\\":\\"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/bS00MjUzMTUyLXFmcGZEcg?revision=5\\"}"}}\],"totalCount":1,"pageInfo":{"\_\_typename":"PageInfo","hasNextPage":false,"endCursor":null,"hasPreviousPage":false,"startCursor":null}},"attachments":{"\_\_typename":"AttachmentConnection","pageInfo":{"\_\_typename":"PageInfo","hasNextPage":false,"endCursor":null,"hasPreviousPage":false,"startCursor":null},"edges":\[\]},"tags":{"\_\_typename":"TagConnection","pageInfo":{"\_\_typename":"PageInfo","hasNextPage":false,"endCursor":null,"hasPreviousPage":false,"startCursor":null},"edges":\[{"\_\_typename":"TagEdge","cursor":"MjUuOXwyLjF8b3wxMHxfTlZffDE","node":{"\_\_typename":"Tag","id":"tag:announcements and product news","text":"announcements and product news","time":"2023-06-15T13:24:17.814-07:00","lastActivityTime":null,"messagesCount":null,"followersCount":null}}\]},"timeToRead":11,"rawTeaser":"

Learn about the latest features and change announcements across Microsoft Entra.

","introduction":"Learn about the latest features and change announcements across Microsoft Entra.","coverImage":{"\_\_typename":"UploadedImage","url":"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/bS00MjUzMTUyLXFmcGZEcg?revision=5","width":479,"height":319},"coverImageProperties":{"\_\_typename":"CoverImageProperties","style":"STANDARD","titlePosition":"BOTTOM","altText":""},"currentRevision":{"\_\_ref":"Revision:revision:4253152\_5"},"latestVersion":{"\_\_typename":"FriendlyVersion","major":"2","minor":"0"},"metrics":{"\_\_typename":"MessageMetrics","views":5421},"read":false,"visibilityScope":"PUBLIC","canonicalUrl":"","seoTitle":"","seoDescription":null,"placeholder":false,"originalMessageForPlaceholder":null,"contributors":{"\_\_typename":"UserConnection","edges":\[\]},"nonCoAuthorContributors":{"\_\_typename":"UserConnection","edges":\[\]},"coAuthors":{"\_\_typename":"UserConnection","edges":\[\]},"blogMessagePolicies":{"\_\_typename":"BlogMessagePolicies","canDoAuthoringActionsOnBlog":{"\_\_typename":"PolicyResult","failureReason":{"\_\_typename":"FailureReason","message":"error.lithium.policies.blog.action\_can\_do\_authoring\_action.accessDenied","key":"error.lithium.policies.blog.action\_can\_do\_authoring\_action.accessDenied","args":\[\]}}},"archivalData":null,"customFields":\[\],"revisions({\\"constraints\\":{\\"isPublished\\":{\\"eq\\":true}}})":{"\_\_typename":"RevisionConnection","totalCount":5}},"Conversation:conversation:4253152":{"\_\_typename":"Conversation","id":"conversation:4253152","solved":false,"topic":{"\_\_ref":"BlogTopicMessage:message:4253152"},"lastPostingActivityTime":"2025-03-12T10:34:03.638-07:00","lastPostTime":"2024-12-06T09:00:00.016-08:00","unreadReplyCount":0,"isSubscribed":false},"ModerationData:moderation\_data:4253152":{"\_\_typename":"ModerationData","id":"moderation\_data:4253152","status":"APPROVED","rejectReason":null,"isReportedAbuse":false,"rejectUser":null,"rejectTime":null,"rejectActorType":null},"AssociatedImage:{\\"url\\":\\"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/bS00MjUzMTUyLXFmcGZEcg?revision=5\\"}":{"\_\_typename":"AssociatedImage","url":"https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/bS00MjUzMTUyLXFmcGZEcg?revision=5","title":"Picture1.png","associationType":"COVER","width":479,"height":319,"altText":""},"Revision:revision:4253152\_5":{"\_\_typename":"Revision","id":"revision:4253152\_5","lastEditTime":"2025-03-12T10:33:52.437-07:00"},"CachedAsset:theme:customTheme1-1763103178757":{"\_\_typename":"CachedAsset","id":"theme:customTheme1-1763103178757","value":{"id":"customTheme1","animation":{"fast":"150ms","normal":"250ms","slow":"500ms","slowest":"750ms","function":"cubic-bezier(0.07, 0.91, 0.51, 1)","\_\_typename":"AnimationThemeSettings"},"avatar":{"borderRadius":"50%","collections":\["default"\],"\_\_typename":"AvatarThemeSettings"},"basics":{"browserIcon":{"imageAssetName":"favicon-1730836283320.png","imageLastModified":"1730836286415","\_\_typename":"ThemeAsset"},"customerLogo":{"imageAssetName":"favicon-1730836271365.png","imageLastModified":"1730836274203","\_\_typename":"ThemeAsset"},"maximumWidthOfPageContent":"1300px","oneColumnNarrowWidth":"1200px","gridGutterWidthMd":"30px","gridGutterWidthXs":"10px","pageWidthStyle":"WIDTH\_OF\_BROWSER","\_\_typename":"BasicsThemeSettings"},"buttons":{"borderRadiusSm":"3px","borderRadius":"3px","borderRadiusLg":"5px","paddingY":"5px","paddingYLg":"7px","paddingYHero":"var(--lia-bs-btn-padding-y-lg)","paddingX":"12px","paddingXLg":"16px","paddingXHero":"60px","fontStyle":"NORMAL","fontWeight":"700","textTransform":"NONE","disabledOpacity":0.5,"primaryTextColor":"var(--lia-bs-white)","primaryTextHoverColor":"var(--lia-bs-white)","primaryTextActiveColor":"var(--lia-bs-white)","primaryBgColor":"var(--lia-bs-primary)","primaryBgHoverColor":"hsl(var(--lia-bs-primary-h), var(--lia-bs-primary-s), calc(var(--lia-bs-primary-l) \* 0.85))","primaryBgActiveColor":"hsl(var(--lia-bs-primary-h), var(--lia-bs-primary-s), calc(var(--lia-bs-primary-l) \* 0.7))","primaryBorder":"1px solid transparent","primaryBorderHover":"1px solid transparent","primaryBorderActive":"1px solid transparent","primaryBorderFocus":"1px solid var(--lia-bs-white)","primaryBoxShadowFocus":"0 0 0 1px var(--lia-bs-primary), 0 0 0 4px hsla(var(--lia-bs-primary-h), var(--lia-bs-primary-s), var(--lia-bs-primary-l), 0.2)","secondaryTextColor":"var(--lia-bs-gray-900)","secondaryTextHoverColor":"hsl(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), calc(var(--lia-bs-gray-900-l) \* 0.95))","secondaryTextActiveColor":"hsl(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), calc(var(--lia-bs-gray-900-l) \* 0.9))","secondaryBgColor":"var(--lia-bs-gray-200)","secondaryBgHoverColor":"hsl(var(--lia-bs-gray-200-h), var(--lia-bs-gray-200-s), calc(var(--lia-bs-gray-200-l) \* 0.96))","secondaryBgActiveColor":"hsl(var(--lia-bs-gray-200-h), var(--lia-bs-gray-200-s), calc(var(--lia-bs-gray-200-l) \* 0.92))","secondaryBorder":"1px solid transparent","secondaryBorderHover":"1px solid transparent","secondaryBorderActive":"1px solid transparent","secondaryBorderFocus":"1px solid transparent","secondaryBoxShadowFocus":"0 0 0 1px var(--lia-bs-primary), 0 0 0 4px hsla(var(--lia-bs-primary-h), var(--lia-bs-primary-s), var(--lia-bs-primary-l), 0.2)","tertiaryTextColor":"var(--lia-bs-gray-900)","tertiaryTextHoverColor":"hsl(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), calc(var(--lia-bs-gray-900-l) \* 0.95))","tertiaryTextActiveColor":"hsl(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), calc(var(--lia-bs-gray-900-l) \* 0.9))","tertiaryBgColor":"transparent","tertiaryBgHoverColor":"transparent","tertiaryBgActiveColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.04)","tertiaryBorder":"1px solid transparent","tertiaryBorderHover":"1px solid hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.08)","tertiaryBorderActive":"1px solid transparent","tertiaryBorderFocus":"1px solid transparent","tertiaryBoxShadowFocus":"0 0 0 1px var(--lia-bs-primary), 0 0 0 4px hsla(var(--lia-bs-primary-h), var(--lia-bs-primary-s), var(--lia-bs-primary-l), 0.2)","destructiveTextColor":"var(--lia-bs-danger)","destructiveTextHoverColor":"hsl(var(--lia-bs-danger-h), var(--lia-bs-danger-s), calc(var(--lia-bs-danger-l) \* 0.95))","destructiveTextActiveColor":"hsl(var(--lia-bs-danger-h), var(--lia-bs-danger-s), calc(var(--lia-bs-danger-l) \* 0.9))","destructiveBgColor":"var(--lia-bs-gray-200)","destructiveBgHoverColor":"hsl(var(--lia-bs-gray-200-h), var(--lia-bs-gray-200-s), calc(var(--lia-bs-gray-200-l) \* 0.96))","destructiveBgActiveColor":"hsl(var(--lia-bs-gray-200-h), var(--lia-bs-gray-200-s), calc(var(--lia-bs-gray-200-l) \* 0.92))","destructiveBorder":"1px solid transparent","destructiveBorderHover":"1px solid transparent","destructiveBorderActive":"1px solid transparent","destructiveBorderFocus":"1px solid transparent","destructiveBoxShadowFocus":"0 0 0 1px var(--lia-bs-primary), 0 0 0 4px hsla(var(--lia-bs-primary-h), var(--lia-bs-primary-s), var(--lia-bs-primary-l), 0.2)","\_\_typename":"ButtonsThemeSettings"},"border":{"color":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.08)","mainContent":"NONE","sideContent":"LIGHT","radiusSm":"3px","radius":"5px","radiusLg":"9px","radius50":"100vw","\_\_typename":"BorderThemeSettings"},"boxShadow":{"xs":"0 0 0 1px hsla(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), var(--lia-bs-gray-900-l), 0.08), 0 3px 0 -1px hsla(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), var(--lia-bs-gray-900-l), 0.16)","sm":"0 2px 4px hsla(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), var(--lia-bs-gray-900-l), 0.12)","md":"0 5px 15px hsla(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), var(--lia-bs-gray-900-l), 0.3)","lg":"0 10px 30px hsla(var(--lia-bs-gray-900-h), var(--lia-bs-gray-900-s), var(--lia-bs-gray-900-l), 0.3)","\_\_typename":"BoxShadowThemeSettings"},"cards":{"bgColor":"var(--lia-panel-bg-color)","borderRadius":"var(--lia-panel-border-radius)","boxShadow":"var(--lia-box-shadow-xs)","\_\_typename":"CardsThemeSettings"},"chip":{"maxWidth":"300px","height":"30px","\_\_typename":"ChipThemeSettings"},"coreTypes":{"defaultMessageLinkColor":"var(--lia-bs-link-color)","defaultMessageLinkDecoration":"none","defaultMessageLinkFontStyle":"NORMAL","defaultMessageLinkFontWeight":"400","defaultMessageFontStyle":"NORMAL","defaultMessageFontWeight":"400","defaultMessageFontFamily":"var(--lia-bs-font-family-base)","forumColor":"#4099E2","forumFontFamily":"var(--lia-bs-font-family-base)","forumFontWeight":"var(--lia-default-message-font-weight)","forumLineHeight":"var(--lia-bs-line-height-base)","forumFontStyle":"var(--lia-default-message-font-style)","forumMessageLinkColor":"var(--lia-default-message-link-color)","forumMessageLinkDecoration":"var(--lia-default-message-link-decoration)","forumMessageLinkFontStyle":"var(--lia-default-message-link-font-style)","forumMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","forumSolvedColor":"#148563","blogColor":"#1CBAA0","blogFontFamily":"var(--lia-bs-font-family-base)","blogFontWeight":"var(--lia-default-message-font-weight)","blogLineHeight":"1.75","blogFontStyle":"var(--lia-default-message-font-style)","blogMessageLinkColor":"var(--lia-default-message-link-color)","blogMessageLinkDecoration":"var(--lia-default-message-link-decoration)","blogMessageLinkFontStyle":"var(--lia-default-message-link-font-style)","blogMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","tkbColor":"#4C6B90","tkbFontFamily":"var(--lia-bs-font-family-base)","tkbFontWeight":"var(--lia-default-message-font-weight)","tkbLineHeight":"1.75","tkbFontStyle":"var(--lia-default-message-font-style)","tkbMessageLinkColor":"var(--lia-default-message-link-color)","tkbMessageLinkDecoration":"var(--lia-default-message-link-decoration)","tkbMessageLinkFontStyle":"var(--lia-default-message-link-font-style)","tkbMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","qandaColor":"#4099E2","qandaFontFamily":"var(--lia-bs-font-family-base)","qandaFontWeight":"var(--lia-default-message-font-weight)","qandaLineHeight":"var(--lia-bs-line-height-base)","qandaFontStyle":"var(--lia-default-message-link-font-style)","qandaMessageLinkColor":"var(--lia-default-message-link-color)","qandaMessageLinkDecoration":"var(--lia-default-message-link-decoration)","qandaMessageLinkFontStyle":"var(--lia-default-message-link-font-style)","qandaMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","qandaSolvedColor":"#3FA023","ideaColor":"#FF8000","ideaFontFamily":"var(--lia-bs-font-family-base)","ideaFontWeight":"var(--lia-default-message-font-weight)","ideaLineHeight":"var(--lia-bs-line-height-base)","ideaFontStyle":"var(--lia-default-message-font-style)","ideaMessageLinkColor":"var(--lia-default-message-link-color)","ideaMessageLinkDecoration":"var(--lia-default-message-link-decoration)","ideaMessageLinkFontStyle":"var(--lia-default-message-link-font-style)","ideaMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","contestColor":"#FCC845","contestFontFamily":"var(--lia-bs-font-family-base)","contestFontWeight":"var(--lia-default-message-font-weight)","contestLineHeight":"var(--lia-bs-line-height-base)","contestFontStyle":"var(--lia-default-message-link-font-style)","contestMessageLinkColor":"var(--lia-default-message-link-color)","contestMessageLinkDecoration":"var(--lia-default-message-link-decoration)","contestMessageLinkFontStyle":"ITALIC","contestMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","occasionColor":"#bc341b","occasionFontFamily":"var(--lia-bs-font-family-base)","occasionFontWeight":"var(--lia-default-message-font-weight)","occasionLineHeight":"var(--lia-bs-line-height-base)","occasionFontStyle":"var(--lia-default-message-font-style)","occasionMessageLinkColor":"var(--lia-default-message-link-color)","occasionMessageLinkDecoration":"var(--lia-default-message-link-decoration)","occasionMessageLinkFontStyle":"var(--lia-default-message-link-font-style)","occasionMessageLinkFontWeight":"var(--lia-default-message-link-font-weight)","grouphubColor":"#333333","categoryColor":"#949494","communityColor":"#FFFFFF","productColor":"#949494","\_\_typename":"CoreTypesThemeSettings"},"colors":{"black":"#000000","white":"#FFFFFF","gray100":"#F7F7F7","gray200":"#F7F7F7","gray300":"#E8E8E8","gray400":"#D9D9D9","gray500":"#CCCCCC","gray600":"#717171","gray700":"#707070","gray800":"#545454","gray900":"#333333","dark":"#545454","light":"#F7F7F7","primary":"#0069D4","secondary":"#333333","bodyText":"#1E1E1E","bodyBg":"#FFFFFF","info":"#409AE2","success":"#41C5AE","warning":"#FCC844","danger":"#BC341B","alertSystem":"#FF6600","textMuted":"#707070","highlight":"#FFFCAD","outline":"var(--lia-bs-primary)","custom":\["#D3F5A4","#243A5E"\],"\_\_typename":"ColorsThemeSettings"},"divider":{"size":"3px","marginLeft":"4px","marginRight":"4px","borderRadius":"50%","bgColor":"var(--lia-bs-gray-600)","bgColorActive":"var(--lia-bs-gray-600)","\_\_typename":"DividerThemeSettings"},"dropdown":{"fontSize":"var(--lia-bs-font-size-sm)","borderColor":"var(--lia-bs-border-color)","borderRadius":"var(--lia-bs-border-radius-sm)","dividerBg":"var(--lia-bs-gray-300)","itemPaddingY":"5px","itemPaddingX":"20px","headerColor":"var(--lia-bs-gray-700)","\_\_typename":"DropdownThemeSettings"},"email":{"link":{"color":"#0069D4","hoverColor":"#0061c2","decoration":"none","hoverDecoration":"underline","\_\_typename":"EmailLinkSettings"},"border":{"color":"#e4e4e4","\_\_typename":"EmailBorderSettings"},"buttons":{"borderRadiusLg":"5px","paddingXLg":"16px","paddingYLg":"7px","fontWeight":"700","primaryTextColor":"#ffffff","primaryTextHoverColor":"#ffffff","primaryBgColor":"#0069D4","primaryBgHoverColor":"#005cb8","primaryBorder":"1px solid transparent","primaryBorderHover":"1px solid transparent","\_\_typename":"EmailButtonsSettings"},"panel":{"borderRadius":"5px","borderColor":"#e4e4e4","\_\_typename":"EmailPanelSettings"},"\_\_typename":"EmailThemeSettings"},"emoji":{"skinToneDefault":"#ffcd43","skinToneLight":"#fae3c5","skinToneMediumLight":"#e2cfa5","skinToneMedium":"#daa478","skinToneMediumDark":"#a78058","skinToneDark":"#5e4d43","\_\_typename":"EmojiThemeSettings"},"heading":{"color":"var(--lia-bs-body-color)","fontFamily":"Segoe UI","fontStyle":"NORMAL","fontWeight":"400","h1FontSize":"34px","h2FontSize":"32px","h3FontSize":"28px","h4FontSize":"24px","h5FontSize":"20px","h6FontSize":"16px","lineHeight":"1.3","subHeaderFontSize":"11px","subHeaderFontWeight":"500","h1LetterSpacing":"normal","h2LetterSpacing":"normal","h3LetterSpacing":"normal","h4LetterSpacing":"normal","h5LetterSpacing":"normal","h6LetterSpacing":"normal","subHeaderLetterSpacing":"2px","h1FontWeight":"var(--lia-bs-headings-font-weight)","h2FontWeight":"var(--lia-bs-headings-font-weight)","h3FontWeight":"var(--lia-bs-headings-font-weight)","h4FontWeight":"var(--lia-bs-headings-font-weight)","h5FontWeight":"var(--lia-bs-headings-font-weight)","h6FontWeight":"var(--lia-bs-headings-font-weight)","\_\_typename":"HeadingThemeSettings"},"icons":{"size10":"10px","size12":"12px","size14":"14px","size16":"16px","size20":"20px","size24":"24px","size30":"30px","size40":"40px","size50":"50px","size60":"60px","size80":"80px","size120":"120px","size160":"160px","\_\_typename":"IconsThemeSettings"},"imagePreview":{"bgColor":"var(--lia-bs-gray-900)","titleColor":"var(--lia-bs-white)","controlColor":"var(--lia-bs-white)","controlBgColor":"var(--lia-bs-gray-800)","\_\_typename":"ImagePreviewThemeSettings"},"input":{"borderColor":"var(--lia-bs-gray-600)","disabledColor":"var(--lia-bs-gray-600)","focusBorderColor":"var(--lia-bs-primary)","labelMarginBottom":"10px","btnFontSize":"var(--lia-bs-font-size-sm)","focusBoxShadow":"0 0 0 3px hsla(var(--lia-bs-primary-h), var(--lia-bs-primary-s), var(--lia-bs-primary-l), 0.2)","checkLabelMarginBottom":"2px","checkboxBorderRadius":"3px","borderRadiusSm":"var(--lia-bs-border-radius-sm)","borderRadius":"var(--lia-bs-border-radius)","borderRadiusLg":"var(--lia-bs-border-radius-lg)","formTextMarginTop":"4px","textAreaBorderRadius":"var(--lia-bs-border-radius)","activeFillColor":"var(--lia-bs-primary)","\_\_typename":"InputThemeSettings"},"loading":{"dotDarkColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.2)","dotLightColor":"hsla(var(--lia-bs-white-h), var(--lia-bs-white-s), var(--lia-bs-white-l), 0.5)","barDarkColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.06)","barLightColor":"hsla(var(--lia-bs-white-h), var(--lia-bs-white-s), var(--lia-bs-white-l), 0.4)","\_\_typename":"LoadingThemeSettings"},"link":{"color":"var(--lia-bs-primary)","hoverColor":"hsl(var(--lia-bs-primary-h), var(--lia-bs-primary-s), calc(var(--lia-bs-primary-l) - 10%))","decoration":"none","hoverDecoration":"underline","\_\_typename":"LinkThemeSettings"},"listGroup":{"itemPaddingY":"15px","itemPaddingX":"15px","borderColor":"var(--lia-bs-gray-300)","\_\_typename":"ListGroupThemeSettings"},"modal":{"contentTextColor":"var(--lia-bs-body-color)","contentBg":"var(--lia-bs-white)","backgroundBg":"var(--lia-bs-black)","smSize":"440px","mdSize":"760px","lgSize":"1080px","backdropOpacity":0.3,"contentBoxShadowXs":"var(--lia-bs-box-shadow-sm)","contentBoxShadow":"var(--lia-bs-box-shadow)","headerFontWeight":"700","\_\_typename":"ModalThemeSettings"},"navbar":{"position":"FIXED","background":{"attachment":null,"clip":null,"color":"var(--lia-bs-white)","imageAssetName":"","imageLastModified":"0","origin":null,"position":"CENTER\_CENTER","repeat":"NO\_REPEAT","size":"COVER","\_\_typename":"BackgroundProps"},"backgroundOpacity":0.8,"paddingTop":"15px","paddingBottom":"15px","borderBottom":"1px solid var(--lia-bs-border-color)","boxShadow":"var(--lia-bs-box-shadow-sm)","brandMarginRight":"30px","brandMarginRightSm":"10px","brandLogoHeight":"30px","linkGap":"10px","linkJustifyContent":"flex-start","linkPaddingY":"5px","linkPaddingX":"10px","linkDropdownPaddingY":"9px","linkDropdownPaddingX":"var(--lia-nav-link-px)","linkColor":"var(--lia-bs-body-color)","linkHoverColor":"var(--lia-bs-primary)","linkFontSize":"var(--lia-bs-font-size-sm)","linkFontStyle":"NORMAL","linkFontWeight":"400","linkTextTransform":"NONE","linkLetterSpacing":"normal","linkBorderRadius":"var(--lia-bs-border-radius-sm)","linkBgColor":"transparent","linkBgHoverColor":"transparent","linkBorder":"none","linkBorderHover":"none","linkBoxShadow":"none","linkBoxShadowHover":"none","linkTextBorderBottom":"none","linkTextBorderBottomHover":"none","dropdownPaddingTop":"10px","dropdownPaddingBottom":"15px","dropdownPaddingX":"10px","dropdownMenuOffset":"2px","dropdownDividerMarginTop":"10px","dropdownDividerMarginBottom":"10px","dropdownBorderColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.08)","controllerBgHoverColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.1)","controllerIconColor":"var(--lia-bs-body-color)","controllerIconHoverColor":"var(--lia-bs-body-color)","controllerTextColor":"var(--lia-nav-controller-icon-color)","controllerTextHoverColor":"var(--lia-nav-controller-icon-hover-color)","controllerHighlightColor":"hsla(30, 100%, 50%)","controllerHighlightTextColor":"var(--lia-yiq-light)","controllerBorderRadius":"var(--lia-border-radius-50)","hamburgerColor":"var(--lia-nav-controller-icon-color)","hamburgerHoverColor":"var(--lia-nav-controller-icon-color)","hamburgerBgColor":"transparent","hamburgerBgHoverColor":"transparent","hamburgerBorder":"none","hamburgerBorderHover":"none","collapseMenuMarginLeft":"20px","collapseMenuDividerBg":"var(--lia-nav-link-color)","collapseMenuDividerOpacity":0.16,"\_\_typename":"NavbarThemeSettings"},"pager":{"textColor":"var(--lia-bs-link-color)","textFontWeight":"var(--lia-font-weight-md)","textFontSize":"var(--lia-bs-font-size-sm)","\_\_typename":"PagerThemeSettings"},"panel":{"bgColor":"var(--lia-bs-white)","borderRadius":"var(--lia-bs-border-radius)","borderColor":"var(--lia-bs-border-color)","boxShadow":"none","\_\_typename":"PanelThemeSettings"},"popover":{"arrowHeight":"8px","arrowWidth":"16px","maxWidth":"300px","minWidth":"100px","headerBg":"var(--lia-bs-white)","borderColor":"var(--lia-bs-border-color)","borderRadius":"var(--lia-bs-border-radius)","boxShadow":"0 0.5rem 1rem hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.15)","\_\_typename":"PopoverThemeSettings"},"prism":{"color":"#000000","bgColor":"#f5f2f0","fontFamily":"var(--font-family-monospace)","fontSize":"var(--lia-bs-font-size-base)","fontWeightBold":"var(--lia-bs-font-weight-bold)","fontStyleItalic":"italic","tabSize":2,"highlightColor":"#b3d4fc","commentColor":"#62707e","punctuationColor":"#6f6f6f","namespaceOpacity":"0.7","propColor":"#990055","selectorColor":"#517a00","operatorColor":"#906736","operatorBgColor":"hsla(0, 0%, 100%, 0.5)","keywordColor":"#0076a9","functionColor":"#d3284b","variableColor":"#c14700","\_\_typename":"PrismThemeSettings"},"rte":{"bgColor":"var(--lia-bs-white)","borderRadius":"var(--lia-panel-border-radius)","boxShadow":" var(--lia-panel-box-shadow)","customColor1":"#bfedd2","customColor2":"#fbeeb8","customColor3":"#f8cac6","customColor4":"#eccafa","customColor5":"#c2e0f4","customColor6":"#2dc26b","customColor7":"#f1c40f","customColor8":"#e03e2d","customColor9":"#b96ad9","customColor10":"#3598db","customColor11":"#169179","customColor12":"#e67e23","customColor13":"#ba372a","customColor14":"#843fa1","customColor15":"#236fa1","customColor16":"#ecf0f1","customColor17":"#ced4d9","customColor18":"#95a5a6","customColor19":"#7e8c8d","customColor20":"#34495e","customColor21":"#000000","customColor22":"#ffffff","defaultMessageHeaderMarginTop":"40px","defaultMessageHeaderMarginBottom":"20px","defaultMessageItemMarginTop":"0","defaultMessageItemMarginBottom":"10px","diffAddedColor":"hsla(170, 53%, 51%, 0.4)","diffChangedColor":"hsla(43, 97%, 63%, 0.4)","diffNoneColor":"hsla(0, 0%, 80%, 0.4)","diffRemovedColor":"hsla(9, 74%, 47%, 0.4)","specialMessageHeaderMarginTop":"40px","specialMessageHeaderMarginBottom":"20px","specialMessageItemMarginTop":"0","specialMessageItemMarginBottom":"10px","tableBgColor":"transparent","tableBorderColor":"var(--lia-bs-gray-700)","tableBorderStyle":"solid","tableCellPaddingX":"5px","tableCellPaddingY":"5px","tableTextColor":"var(--lia-bs-body-color)","tableVerticalAlign":"middle","\_\_typename":"RteThemeSettings"},"tags":{"bgColor":"var(--lia-bs-gray-200)","bgHoverColor":"var(--lia-bs-gray-400)","borderRadius":"var(--lia-bs-border-radius-sm)","color":"var(--lia-bs-body-color)","hoverColor":"var(--lia-bs-body-color)","fontWeight":"var(--lia-font-weight-md)","fontSize":"var(--lia-font-size-xxs)","textTransform":"UPPERCASE","letterSpacing":"0.5px","\_\_typename":"TagsThemeSettings"},"toasts":{"borderRadius":"var(--lia-bs-border-radius)","paddingX":"12px","\_\_typename":"ToastsThemeSettings"},"typography":{"fontFamilyBase":"Segoe UI","fontStyleBase":"NORMAL","fontWeightBase":"400","fontWeightLight":"300","fontWeightNormal":"400","fontWeightMd":"500","fontWeightBold":"700","letterSpacingSm":"normal","letterSpacingXs":"normal","lineHeightBase":"1.5","fontSizeBase":"16px","fontSizeXxs":"11px","fontSizeXs":"12px","fontSizeSm":"14px","fontSizeLg":"20px","fontSizeXl":"24px","smallFontSize":"14px","customFonts":\[{"source":"SERVER","name":"Segoe UI","styles":\[{"style":"NORMAL","weight":"400","\_\_typename":"FontStyleData"},{"style":"NORMAL","weight":"300","\_\_typename":"FontStyleData"},{"style":"NORMAL","weight":"600","\_\_typename":"FontStyleData"},{"style":"NORMAL","weight":"700","\_\_typename":"FontStyleData"},{"style":"ITALIC","weight":"400","\_\_typename":"FontStyleData"}\],"assetNames":\["SegoeUI-normal-400.woff2","SegoeUI-normal-300.woff2","SegoeUI-normal-600.woff2","SegoeUI-normal-700.woff2","SegoeUI-italic-400.woff2"\],"\_\_typename":"CustomFont"},{"source":"SERVER","name":"MWF Fluent Icons","styles":\[{"style":"NORMAL","weight":"400","\_\_typename":"FontStyleData"}\],"assetNames":\["MWFFluentIcons-normal-400.woff2"\],"\_\_typename":"CustomFont"}\],"\_\_typename":"TypographyThemeSettings"},"unstyledListItem":{"marginBottomSm":"5px","marginBottomMd":"10px","marginBottomLg":"15px","marginBottomXl":"20px","marginBottomXxl":"25px","\_\_typename":"UnstyledListItemThemeSettings"},"yiq":{"light":"#ffffff","dark":"#000000","\_\_typename":"YiqThemeSettings"},"colorLightness":{"primaryDark":0.36,"primaryLight":0.74,"primaryLighter":0.89,"primaryLightest":0.95,"infoDark":0.39,"infoLight":0.72,"infoLighter":0.85,"infoLightest":0.93,"successDark":0.24,"successLight":0.62,"successLighter":0.8,"successLightest":0.91,"warningDark":0.39,"warningLight":0.68,"warningLighter":0.84,"warningLightest":0.93,"dangerDark":0.41,"dangerLight":0.72,"dangerLighter":0.89,"dangerLightest":0.95,"\_\_typename":"ColorLightnessThemeSettings"},"localOverride":false,"\_\_typename":"Theme"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/common/Loading/LoadingDot-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/common/Loading/LoadingDot-1763103177988","value":{"title":"Loading..."},"localOverride":false},"CachedAsset:quilt:o365.prod:pages/blogs/BlogMessagePage:board:microsoft-entra-blog-1763103177200":{"\_\_typename":"CachedAsset","id":"quilt:o365.prod:pages/blogs/BlogMessagePage:board:microsoft-entra-blog-1763103177200","value":{"id":"BlogMessagePage","container":{"id":"Common","headerProps":{"backgroundImageProps":null,"backgroundColor":null,"addComponents":null,"removeComponents":\["community.widget.bannerWidget"\],"componentOrder":null,"\_\_typename":"QuiltContainerSectionProps"},"headerComponentProps":{"community.widget.breadcrumbWidget":{"disableLastCrumbForDesktop":false}},"footerProps":null,"footerComponentProps":null,"items":\[{"id":"blog-article","layout":"ONE\_COLUMN","bgColor":null,"showTitle":null,"showDescription":null,"textPosition":null,"textColor":null,"sectionEditLevel":"LOCKED","bgImage":null,"disableSpacing":null,"edgeToEdgeDisplay":null,"fullHeight":null,"showBorder":null,"\_\_typename":"OneColumnQuiltSection","columnMap":{"main":\[{"id":"blogs.widget.blogArticleWidget","className":"lia-blog-container","props":null,"\_\_typename":"QuiltComponent"}\],"\_\_typename":"OneSectionColumns"}},{"id":"section-1729184836777","layout":"MAIN\_SIDE","bgColor":"transparent","showTitle":false,"showDescription":false,"textPosition":"CENTER","textColor":"var(--lia-bs-body-color)","sectionEditLevel":null,"bgImage":null,"disableSpacing":null,"edgeToEdgeDisplay":null,"fullHeight":null,"showBorder":null,"\_\_typename":"MainSideQuiltSection","columnMap":{"main":\[\],"side":\[\],"\_\_typename":"MainSideSectionColumns"}}\],"\_\_typename":"QuiltContainer"},"\_\_typename":"Quilt","localOverride":false},"localOverride":false},"CachedAsset:text:en\_US-components/common/EmailVerification-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/common/EmailVerification-1763103177988","value":{"email.verification.title":"Email Verification Required","email.verification.message.update.email":"To participate in the community, you must first verify your email address. The verification email was sent to {email}. To change your email, visit My Settings.","email.verification.message.resend.email":"To participate in the community, you must first verify your email address. The verification email was sent to {email}. Resend email."},"localOverride":false},"CachedAsset:text:en\_US-pages/blogs/BlogMessagePage-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-pages/blogs/BlogMessagePage-1763103177988","value":{"title":"{contextMessageSubject} \| {communityTitle}","errorMissing":"This blog post cannot be found","name":"Blog Message Page","section.blog-article.title":"Blog Post","archivedMessageTitle":"This Content Has Been Archived","section.section-1729184836777.title":"","section.section-1729184836777.description":"","section.CncIde.title":"Blog Post","section.tifEmD.description":"","section.tifEmD.title":""},"localOverride":false},"CachedAsset:quiltWrapper:o365.prod:Common:1763103177612":{"\_\_typename":"CachedAsset","id":"quiltWrapper:o365.prod:Common:1763103177612","value":{"id":"Common","header":{"backgroundImageProps":{"assetName":null,"backgroundSize":"COVER","backgroundRepeat":"NO\_REPEAT","backgroundPosition":"CENTER\_CENTER","lastModified":null,"\_\_typename":"BackgroundImageProps"},"backgroundColor":"transparent","items":\[{"id":"community.widget.navbarWidget","props":{"showUserName":true,"showRegisterLink":true,"useIconLanguagePicker":true,"useLabelLanguagePicker":true,"style":{"boxShadow":"var(--lia-bs-box-shadow-sm)","linkFontWeight":"400","controllerHighlightColor":"hsla(30, 100%, 50%)","dropdownDividerMarginBottom":"10px","hamburgerBorderHover":"none","linkFontSize":"14px","linkBoxShadowHover":"none","backgroundOpacity":0.8,"controllerBorderRadius":"var(--lia-border-radius-50)","hamburgerBgColor":"transparent","linkTextBorderBottom":"none","hamburgerColor":"var(--lia-nav-controller-icon-color)","brandLogoHeight":"30px","linkLetterSpacing":"normal","linkBgHoverColor":"transparent","collapseMenuDividerOpacity":0.16,"paddingBottom":"15px","dropdownPaddingBottom":"15px","dropdownMenuOffset":"2px","hamburgerBgHoverColor":"transparent","borderBottom":"1px solid var(--lia-bs-border-color)","hamburgerBorder":"none","dropdownPaddingX":"10px","brandMarginRightSm":"10px","linkBoxShadow":"none","linkJustifyContent":"flex-start","linkColor":"var(--lia-bs-body-color)","collapseMenuDividerBg":"var(--lia-nav-link-color)","dropdownPaddingTop":"10px","controllerTextColor":"var(--lia-nav-controller-icon-color)","controllerHighlightTextColor":"var(--lia-yiq-dark)","background":{"imageAssetName":"","color":"var(--lia-bs-white)","size":"COVER","repeat":"NO\_REPEAT","position":"CENTER\_CENTER","imageLastModified":""},"linkBorderRadius":"var(--lia-bs-border-radius-sm)","linkHoverColor":"var(--lia-bs-body-color)","position":"FIXED","linkBorder":"none","linkTextBorderBottomHover":"2px solid var(--lia-bs-primary)","brandMarginRight":"30px","hamburgerHoverColor":"var(--lia-nav-controller-icon-color)","linkBorderHover":"none","collapseMenuMarginLeft":"20px","linkFontStyle":"NORMAL","linkPaddingX":"10px","controllerTextHoverColor":"var(--lia-nav-controller-icon-hover-color)","paddingTop":"15px","linkPaddingY":"5px","linkTextTransform":"NONE","dropdownBorderColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.08)","controllerBgHoverColor":"hsla(var(--lia-bs-black-h), var(--lia-bs-black-s), var(--lia-bs-black-l), 0.1)","linkDropdownPaddingX":"var(--lia-nav-link-px)","linkBgColor":"transparent","linkDropdownPaddingY":"9px","controllerIconColor":"var(--lia-bs-body-color)","dropdownDividerMarginTop":"10px","linkGap":"10px","controllerIconHoverColor":"var(--lia-bs-body-color)"},"links":{"sideLinks":\[\],"logoLinks":\[\],"mainLinks":\[{"children":\[\],"linkType":"INTERNAL","id":"gxcuf89792","params":{},"routeName":"CommunityPage"},{"children":\[\],"linkType":"EXTERNAL","id":"community-hub-link","url":"/Directory","target":"SELF"},{"children":\[{"linkType":"INTERNAL","id":"Common-microsoft365-link","params":{"categoryId":"microsoft365"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-windows-link","params":{"categoryId":"Windows"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoft-security-link","params":{"categoryId":"microsoft-security"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoft-teams-link","params":{"categoryId":"MicrosoftTeams"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-azure-link","params":{"categoryId":"Azure"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-content\_management-link","params":{"categoryId":"Content\_Management"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoftintune-link","params":{"categoryId":"microsoftintune"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-exchange-link","params":{"categoryId":"Exchange"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-windows-server-link","params":{"categoryId":"Windows-Server"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-outlook-link","params":{"categoryId":"Outlook"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoft365-copilot-link","params":{"categoryId":"Microsoft365Copilot"},"routeName":"CategoryPage"},{"linkType":"EXTERNAL","id":"Common\_Enntvz-view-all-products-link","url":"/Directory","target":"SELF"}\],"linkType":"EXTERNAL","id":"products-link","url":"/","target":"SELF"},{"children":\[{"linkType":"INTERNAL","id":"Common-education-sector-link","params":{"categoryId":"EducationSector"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-partner-community-link","params":{"categoryId":"PartnerCommunity"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-healthcare-and-life-sciences-link","params":{"categoryId":"HealthcareAndLifeSciences"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-i-t-ops-talk-link","params":{"categoryId":"ITOpsTalk"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-public-sector-link","params":{"categoryId":"PublicSector"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoftfor-nonprofits-link","params":{"categoryId":"MicrosoftforNonprofits"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-io-t-link","params":{"categoryId":"IoT"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-mvp-link","params":{"categoryId":"mvp"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoft-mechanics-link","params":{"categoryId":"MicrosoftMechanics"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-driving-adoption-link","params":{"categoryId":"DrivingAdoption"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoft-learn-for-educators-link","params":{"categoryId":"microsoft-learn-for-educators"},"routeName":"CategoryPage"}\],"linkType":"EXTERNAL","id":"topics-link","url":"/","target":"SELF"},{"children":\[\],"linkType":"EXTERNAL","id":"all-blogs-link","url":"/Blogs","target":"SELF"},{"children":\[\],"linkType":"EXTERNAL","id":"all-events-link","url":"/Events","target":"SELF"},{"children":\[{"linkType":"INTERNAL","id":"Skills-Hub-link","params":{"categoryId":"skills-hub"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Skills-Hub-Blog","params":{"boardId":"skills-hub-blog","categoryId":"skills-hub"},"routeName":"BlogBoardPage"},{"linkType":"EXTERNAL","id":"ms-learn-ext-LD","url":"/category/skills-hub?tab=grouphub","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-dynamics","url":"https://docs.microsoft.com/learn/dynamics365/?WT.mc\_id=techcom\_header-webpage-m365","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-m365","url":"https://docs.microsoft.com/learn/m365/?wt.mc\_id=techcom\_header-webpage-m365","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-security","url":"https://docs.microsoft.com/learn/topics/sci/?wt.mc\_id=techcom\_header-webpage-m365","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-pp","url":"https://docs.microsoft.com/learn/powerplatform/?wt.mc\_id=techcom\_header-webpage-powerplatform","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-github","url":"https://docs.microsoft.com/learn/github/?wt.mc\_id=techcom\_header-webpage-github","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-teams","url":"https://docs.microsoft.com/learn/teams/?wt.mc\_id=techcom\_header-webpage-teams","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-net","url":"https://docs.microsoft.com/learn/dotnet/?wt.mc\_id=techcom\_header-webpage-dotnet","target":"BLANK"},{"linkType":"EXTERNAL","id":"ms-learn-ext-azure","url":"https://docs.microsoft.com/learn/azure/?WT.mc\_id=techcom\_header-webpage-m365","target":"BLANK"}\],"linkType":"INTERNAL","id":"Skills-Hub","params":{"categoryId":"skills-hub"},"routeName":"CategoryPage"},{"children":\[{"linkType":"INTERNAL","id":"Common-community-info-center-link","params":{"categoryId":"Community-Info-Center"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-usergroups-link","params":{"categoryId":"usergroups"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-community-news-desk-link","params":{"categoryId":"CommunityNewsDesk"},"routeName":"CategoryPage"},{"linkType":"INTERNAL","id":"Common-microsoft-global-community-initiative-link","params":{"categoryId":"microsoft-global-community-initiative"},"routeName":"CategoryPage"}\],"linkType":"INTERNAL","id":"Common-gxcuf89792-community","params":{},"routeName":"CommunityPage"}\]},"showSearchIcon":true,"languagePickerStyle":"iconAndLabel"},"\_\_typename":"QuiltComponent"},{"id":"community.widget.breadcrumbWidget","props":{"backgroundColor":"transparent","linkHighlightColor":"var(--lia-bs-primary)","visualEffects":{"showBottomBorder":true},"linkTextColor":"var(--lia-bs-gray-700)"},"\_\_typename":"QuiltComponent"},{"id":"custom.widget.CommunityBanner","props":{"widgetVisibility":"signedInOrAnonymous","useTitle":true,"usePageWidth":false,"useBackground":false,"title":"","lazyLoad":false},"\_\_typename":"QuiltComponent"},{"id":"custom.widget.ChatbotWidget","props":{"customComponentId":"custom.widget.ChatbotWidget","cDisplay\_form":true,"useBackground":false},"\_\_typename":"QuiltComponent"},{"id":"custom.widget.HeroBanner","props":{"widgetVisibility":"signedInOrAnonymous","usePageWidth":false,"useTitle":true,"cMax\_items":3,"useBackground":false,"title":"","lazyLoad":false,"widgetChooser":"custom.widget.HeroBanner"},"\_\_typename":"QuiltComponent"}\],"\_\_typename":"QuiltWrapperSection"},"footer":{"backgroundImageProps":{"assetName":null,"backgroundSize":"COVER","backgroundRepeat":"NO\_REPEAT","backgroundPosition":"CENTER\_CENTER","lastModified":null,"\_\_typename":"BackgroundImageProps"},"backgroundColor":"transparent","items":\[{"id":"custom.widget.SocialSharing","props":{"widgetVisibility":"signedInOrAnonymous","useTitle":true,"useBackground":false,"title":"","lazyLoad":false},"\_\_typename":"QuiltComponent"},{"id":"custom.widget.MicrosoftFooter","props":{"widgetVisibility":"signedInOrAnonymous","useTitle":true,"useBackground":false,"title":"","lazyLoad":false},"\_\_typename":"QuiltComponent"}\],"\_\_typename":"QuiltWrapperSection"},"\_\_typename":"QuiltWrapper","localOverride":false},"localOverride":false},"CachedAsset:text:en\_US-components/common/ActionFeedback-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/common/ActionFeedback-1763103177988","value":{"joinedGroupHub.title":"Welcome","joinedGroupHub.message":"You are now a member of this group and are subscribed to updates.","groupHubInviteNotFound.title":"Invitation Not Found","groupHubInviteNotFound.message":"Sorry, we could not find your invitation to the group. The owner may have canceled the invite.","groupHubNotFound.title":"Group Not Found","groupHubNotFound.message":"The grouphub you tried to join does not exist. It may have been deleted.","existingGroupHubMember.title":"Already Joined","existingGroupHubMember.message":"You are already a member of this group.","accountLocked.title":"Account Locked","accountLocked.message":"Your account has been locked due to multiple failed attempts. Try again in {lockoutTime} minutes.","editedGroupHub.title":"Changes Saved","editedGroupHub.message":"Your group has been updated.","leftGroupHub.title":"Goodbye","leftGroupHub.message":"You are no longer a member of this group and will not receive future updates.","deletedGroupHub.title":"Deleted","deletedGroupHub.message":"The group has been deleted.","groupHubCreated.title":"Group Created","groupHubCreated.message":"{groupHubName} is ready to use","accountClosed.title":"Account Closed","accountClosed.message":"The account has been closed and you will now be redirected to the homepage","resetTokenExpired.title":"Reset Password Link has Expired","resetTokenExpired.message":"Try resetting your password again","invalidUrl.title":"Invalid URL","invalidUrl.message":"The URL you're using is not recognized. Verify your URL and try again.","accountClosedForUser.title":"Account Closed","accountClosedForUser.message":"{userName}'s account is closed","inviteTokenInvalid.title":"Invitation Invalid","inviteTokenInvalid.message":"Your invitation to the community has been canceled or expired.","inviteTokenError.title":"Invitation Verification Failed","inviteTokenError.message":"The url you are utilizing is not recognized. Verify your URL and try again","pageNotFound.title":"Access Denied","pageNotFound.message":"You do not have access to this area of the community or it doesn't exist","eventAttending.title":"Responded as Attending","eventAttending.message":"You'll be notified when there's new activity and reminded as the event approaches","eventInterested.title":"Responded as Interested","eventInterested.message":"You'll be notified when there's new activity and reminded as the event approaches","eventNotFound.title":"Event Not Found","eventNotFound.message":"The event you tried to respond to does not exist.","redirectToRelatedPage.title":"Showing Related Content","redirectToRelatedPageForBaseUsers.title":"Showing Related Content","redirectToRelatedPageForBaseUsers.message":"The content you are trying to access is archived","redirectToRelatedPage.message":"The content you are trying to access is archived","relatedUrl.archivalLink.flyoutMessage":"The content you are trying to access is archived View Archived Content"},"localOverride":false},"CachedAsset:component:custom.widget.CommunityBanner-en-us-1763103224201":{"\_\_typename":"CachedAsset","id":"component:custom.widget.CommunityBanner-en-us-1763103224201","value":{"component":{"id":"custom.widget.CommunityBanner","template":{"id":"CommunityBanner","markupLanguage":"REACT","style":null,"texts":{},"defaults":{"config":{"applicablePages":\[\],"description":null,"fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"components":\[{"id":"custom.widget.CommunityBanner","form":null,"config":null,"props":\[\],"\_\_typename":"Component"}\],"grouping":"CUSTOM","\_\_typename":"ComponentTemplate"},"properties":{"config":{"applicablePages":\[\],"description":null,"fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"form":null,"\_\_typename":"Component","localOverride":false},"globalCss":null,"form":null},"localOverride":false},"CachedAsset:component:custom.widget.ChatbotWidget-en-us-1763103224201":{"\_\_typename":"CachedAsset","id":"component:custom.widget.ChatbotWidget-en-us-1763103224201","value":{"component":{"id":"custom.widget.ChatbotWidget","template":{"id":"ChatbotWidget","markupLanguage":"REACT","style":null,"texts":{"chatbot.references.title":"Related Articles","chatbot.welcome.title":"Welcome!","chatbot.welcome.description":"I'm here to help you explore and discover great content.","chatbot.welcome.prompt":"Ask me a question or choose a suggestion below to get started:","chatbot.welcome.cta":"Let's dive in—what would you like to discover today?","chatbot.status.typing":"Assistant is typing…","chatbot.status.error":"error","chatbot.error.response":"Failed to get response. Please try again.","chatbot.error.processing":"There was an error processing your message.","chatbot.error.configuration":"API URL not configured","chatbot.error.network":"Network error occurred. Please check your connection and try again.","chatbot.error.timeout":"Request timed out. Please try again.","chatbot.error.emptyResponse":"I couldn't generate a response. Please try rephrasing your question.","chatbot.buttons.send":"Send","chatbot.buttons.close":"Close chat","chatbot.buttons.newChat":"Start new chat","chatbot.buttons.collapse":"Collapse chat panel","chatbot.buttons.expand":"Expand chat panel","chatbot.buttons.fullscreen":"Enter fullscreen","chatbot.buttons.exitFullscreen":"Exit fullscreen","chatbot.buttons.like":"Like this response","chatbot.buttons.dislike":"Dislike this response","chatbot.buttons.removeLike":"Remove like","chatbot.buttons.removeDislike":"Remove dislike","chatbot.aria.chatInput":"Chat input","chatbot.aria.sendMessage":"Send message","chatbot.aria.openChat":"Open chat assistant","chatbot.aria.closeChat":"Close chat assistant","chatbot.defaults.title":"Ask Tech Community","chatbot.defaults.subtitle":"Ask questions – get answers","chatbot.defaults.entryHeading":"Find answers","chatbot.defaults.entrySubtext":"Ask the agent","chatbot.defaults.placeholder":"Type your message…","chatbot.defaults.initialMessage":"Hi! I'm your assistant. Ask me something or pick a suggestion below to begin.","chatbot.suggestions.findBlogs":"Find insightful blogs","chatbot.suggestions.exploreEvents":"Explore upcoming events","chatbot.suggestions.startJourney":"Start your journey with something new","chatbot.dialog.endConversation":"End conversation","chatbot.dialog.confirmEndConversation":"Do you want to end this conversation and start over?","chatbot.dialog.endConversationButton":"End conversation","chatbot.dialog.cancel":"Cancel","chatbot.error.genericServiceUnavailable":"The service is currently unavailable. Please try again later.","chatbot.error.noResults":"We couldn’t find any results for your query. Please try different keywords or refine your search."},"defaults":{"config":{"applicablePages":\[\],"description":null,"fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"components":\[{"id":"custom.widget.ChatbotWidget","form":null,"config":null,"props":\[\],"\_\_typename":"Component"}\],"grouping":"CUSTOM","\_\_typename":"ComponentTemplate"},"properties":{"config":{"applicablePages":\[\],"description":null,"fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"form":null,"\_\_typename":"Component","localOverride":false},"globalCss":null,"form":null},"localOverride":false},"CachedAsset:component:custom.widget.HeroBanner-en-us-1763103224201":{"\_\_typename":"CachedAsset","id":"component:custom.widget.HeroBanner-en-us-1763103224201","value":{"component":{"id":"custom.widget.HeroBanner","template":{"id":"HeroBanner","markupLanguage":"REACT","style":null,"texts":{"searchPlaceholderText":"Search this community","followActionText":"Follow","unfollowActionText":"Following","searchOnHoverText":"Please enter your search term(s) and then press return key to complete a search.","blogs.sidebar.pagetitle":"Latest Blogs \| Microsoft Tech Community","followThisNode":"Follow this node","unfollowThisNode":"Unfollow this node","customField.teamsLink.title":"Microsoft teams link","customField.teamsLink.label":"Teams meeting url"},"defaults":{"config":{"applicablePages":\[\],"description":null,"fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[{"id":"max\_items","dataType":"NUMBER","list":false,"defaultValue":"3","label":"Max Items","description":"The maximum number of items to display in the carousel","possibleValues":null,"control":"INPUT","\_\_typename":"PropDefinition"}\],"\_\_typename":"ComponentProperties"},"components":\[{"id":"custom.widget.HeroBanner","form":{"fields":\[{"id":"widgetChooser","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"title","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"useTitle","validation":null,"noValidation":null,"dataType":"BOOLEAN","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"useBackground","validation":null,"noValidation":null,"dataType":"BOOLEAN","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"widgetVisibility","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"moreOptions","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"cMax\_items","validation":null,"noValidation":null,"dataType":"NUMBER","list":false,"control":"INPUT","defaultValue":"3","label":"Max Items","description":"The maximum number of items to display in the carousel","possibleValues":null,"\_\_typename":"FormField"}\],"layout":{"rows":\[{"id":"widgetChooserGroup","type":"fieldset","as":null,"items":\[{"id":"widgetChooser","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"titleGroup","type":"fieldset","as":null,"items":\[{"id":"title","className":null,"\_\_typename":"FormFieldRef"},{"id":"useTitle","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"useBackground","type":"fieldset","as":null,"items":\[{"id":"useBackground","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"widgetVisibility","type":"fieldset","as":null,"items":\[{"id":"widgetVisibility","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"moreOptionsGroup","type":"fieldset","as":null,"items":\[{"id":"moreOptions","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"componentPropsGroup","type":"fieldset","as":null,"items":\[{"id":"cMax\_items","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"}\],"actionButtons":null,"className":"custom\_widget\_HeroBanner\_form","formGroupFieldSeparator":"divider","\_\_typename":"FormLayout"},"\_\_typename":"Form"},"config":null,"props":\[\],"\_\_typename":"Component"}\],"grouping":"CUSTOM","\_\_typename":"ComponentTemplate"},"properties":{"config":{"applicablePages":\[\],"description":null,"fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[{"id":"max\_items","dataType":"NUMBER","list":false,"defaultValue":"3","label":"Max Items","description":"The maximum number of items to display in the carousel","possibleValues":null,"control":"INPUT","\_\_typename":"PropDefinition"}\],"\_\_typename":"ComponentProperties"},"form":{"fields":\[{"id":"widgetChooser","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"title","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"useTitle","validation":null,"noValidation":null,"dataType":"BOOLEAN","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"useBackground","validation":null,"noValidation":null,"dataType":"BOOLEAN","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"widgetVisibility","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"moreOptions","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"cMax\_items","validation":null,"noValidation":null,"dataType":"NUMBER","list":false,"control":"INPUT","defaultValue":"3","label":"Max Items","description":"The maximum number of items to display in the carousel","possibleValues":null,"\_\_typename":"FormField"}\],"layout":{"rows":\[{"id":"widgetChooserGroup","type":"fieldset","as":null,"items":\[{"id":"widgetChooser","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"titleGroup","type":"fieldset","as":null,"items":\[{"id":"title","className":null,"\_\_typename":"FormFieldRef"},{"id":"useTitle","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"useBackground","type":"fieldset","as":null,"items":\[{"id":"useBackground","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"widgetVisibility","type":"fieldset","as":null,"items":\[{"id":"widgetVisibility","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"moreOptionsGroup","type":"fieldset","as":null,"items":\[{"id":"moreOptions","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"componentPropsGroup","type":"fieldset","as":null,"items":\[{"id":"cMax\_items","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"}\],"actionButtons":null,"className":"custom\_widget\_HeroBanner\_form","formGroupFieldSeparator":"divider","\_\_typename":"FormLayout"},"\_\_typename":"Form"},"\_\_typename":"Component","localOverride":false},"globalCss":null,"form":{"fields":\[{"id":"widgetChooser","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"title","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"useTitle","validation":null,"noValidation":null,"dataType":"BOOLEAN","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"useBackground","validation":null,"noValidation":null,"dataType":"BOOLEAN","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"widgetVisibility","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"moreOptions","validation":null,"noValidation":null,"dataType":"STRING","list":null,"control":null,"defaultValue":null,"label":null,"description":null,"possibleValues":null,"\_\_typename":"FormField"},{"id":"cMax\_items","validation":null,"noValidation":null,"dataType":"NUMBER","list":false,"control":"INPUT","defaultValue":"3","label":"Max Items","description":"The maximum number of items to display in the carousel","possibleValues":null,"\_\_typename":"FormField"}\],"layout":{"rows":\[{"id":"widgetChooserGroup","type":"fieldset","as":null,"items":\[{"id":"widgetChooser","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"titleGroup","type":"fieldset","as":null,"items":\[{"id":"title","className":null,"\_\_typename":"FormFieldRef"},{"id":"useTitle","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"useBackground","type":"fieldset","as":null,"items":\[{"id":"useBackground","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"widgetVisibility","type":"fieldset","as":null,"items":\[{"id":"widgetVisibility","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"moreOptionsGroup","type":"fieldset","as":null,"items":\[{"id":"moreOptions","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"},{"id":"componentPropsGroup","type":"fieldset","as":null,"items":\[{"id":"cMax\_items","className":null,"\_\_typename":"FormFieldRef"}\],"props":null,"legend":null,"description":null,"className":null,"viewVariant":null,"toggleState":null,"\_\_typename":"FormFieldset"}\],"actionButtons":null,"className":"custom\_widget\_HeroBanner\_form","formGroupFieldSeparator":"divider","\_\_typename":"FormLayout"},"\_\_typename":"Form"}},"localOverride":false},"CachedAsset:component:custom.widget.SocialSharing-en-us-1763103224201":{"\_\_typename":"CachedAsset","id":"component:custom.widget.SocialSharing-en-us-1763103224201","value":{"component":{"id":"custom.widget.SocialSharing","template":{"id":"SocialSharing","markupLanguage":"HANDLEBARS","style":".sharePage {\\n display: flex;\\n justify-content: center;\\n background: #d7d7d7;\\n padding: 0px;\\n height: 60px;\\n}\\n.singleSocialIcons {\\n display: flex;\\n gap: 12px;\\n list-style-type: none;\\n padding: 0px;\\n margin: 0;\\n}\\n.containers {\\n display: flex;\\n gap: 30px;\\n}\\n\\n.listIcon {\\n align-content: center;\\n}\\n.headingShare {\\n display: inline;\\n margin-right: 25px;\\n margin-bottom: 0px;\\n font-size: 20px;\\n font-weight: 550;\\n align-content: center;\\n}\\n\\n@media (max-width: 990px) {\\n .sharePage {\\n display: flex;\\n justify-content: center;\\n }\\n\\n .containers {\\n display: inline-block;\\n justify-content: center;\\n align-content: center;\\n align-items: center;\\n }\\n .headingShare {\\n display: flex;\\n justify-content: center;\\n }\\n .singleSocialIcons {\\n }\\n}\\n","texts":{},"defaults":{"config":{"applicablePages":\[\],"description":"Adds buttons to share to various social media websites","fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"components":\[{"id":"custom.widget.SocialSharing","form":null,"config":null,"props":\[\],"\_\_typename":"Component"}\],"grouping":"CUSTOM","\_\_typename":"ComponentTemplate"},"properties":{"config":{"applicablePages":\[\],"description":"Adds buttons to share to various social media websites","fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"form":null,"\_\_typename":"Component","localOverride":false},"globalCss":{"css":".custom\_widget\_SocialSharing\_sharePage\_6x3n8\_1 {\\n display: flex;\\n justify-content: center;\\n background: #d7d7d7;\\n padding: 0;\\n height: 3.75rem;\\n}\\n.custom\_widget\_SocialSharing\_singleSocialIcons\_6x3n8\_8 {\\n display: flex;\\n gap: 0.75rem;\\n list-style-type: none;\\n padding: 0;\\n margin: 0;\\n}\\n.custom\_widget\_SocialSharing\_containers\_6x3n8\_15 {\\n display: flex;\\n gap: 1.875rem;\\n}\\n.custom\_widget\_SocialSharing\_listIcon\_6x3n8\_20 {\\n align-content: center;\\n}\\n.custom\_widget\_SocialSharing\_headingShare\_6x3n8\_23 {\\n display: inline;\\n margin-right: 1.5625rem;\\n margin-bottom: 0;\\n font-size: 1.25rem;\\n font-weight: 550;\\n align-content: center;\\n}\\n@media (max-width: 990px) {\\n .custom\_widget\_SocialSharing\_sharePage\_6x3n8\_1 {\\n display: flex;\\n justify-content: center;\\n }\\n\\n .custom\_widget\_SocialSharing\_containers\_6x3n8\_15 {\\n display: inline-block;\\n justify-content: center;\\n align-content: center;\\n align-items: center;\\n }\\n .custom\_widget\_SocialSharing\_headingShare\_6x3n8\_23 {\\n display: flex;\\n justify-content: center;\\n }\\n .custom\_widget\_SocialSharing\_singleSocialIcons\_6x3n8\_8 {\\n }\\n}\\n","tokens":{"sharePage":"custom\_widget\_SocialSharing\_sharePage\_6x3n8\_1","singleSocialIcons":"custom\_widget\_SocialSharing\_singleSocialIcons\_6x3n8\_8","containers":"custom\_widget\_SocialSharing\_containers\_6x3n8\_15","listIcon":"custom\_widget\_SocialSharing\_listIcon\_6x3n8\_20","headingShare":"custom\_widget\_SocialSharing\_headingShare\_6x3n8\_23"}},"form":null},"localOverride":false},"CachedAsset:component:custom.widget.MicrosoftFooter-en-us-1763103224201":{"\_\_typename":"CachedAsset","id":"component:custom.widget.MicrosoftFooter-en-us-1763103224201","value":{"component":{"id":"custom.widget.MicrosoftFooter","template":{"id":"MicrosoftFooter","markupLanguage":"HANDLEBARS","style":".context-uhf {\\r\\n min-width: 280px;\\r\\n font-size: 15px;\\r\\n box-sizing: border-box;\\r\\n -ms-text-size-adjust: 100%;\\r\\n -webkit-text-size-adjust: 100%;\\r\\n & \*,\\r\\n & \*:before,\\r\\n & \*:after {\\r\\n box-sizing: inherit;\\r\\n }\\r\\n a.c-uhff-link {\\r\\n color: #616161;\\r\\n word-break: break-word;\\r\\n text-decoration: none;\\r\\n }\\r\\n &a:link,\\r\\n &a:focus,\\r\\n &a:hover,\\r\\n &a:active,\\r\\n &a:visited {\\r\\n text-decoration: none;\\r\\n color: inherit;\\r\\n }\\r\\n & div {\\r\\n font-family: 'Segoe UI', SegoeUI, 'Helvetica Neue', Helvetica, Arial, sans-serif;\\r\\n }\\r\\n}\\r\\n.c-uhff {\\r\\n background: #f2f2f2;\\r\\n margin: -1.5625;\\r\\n width: auto;\\r\\n height: auto;\\r\\n}\\r\\n.c-uhff-nav {\\r\\n margin: 0 auto;\\r\\n max-width: calc(1600px + 10%);\\r\\n padding: 0 5%;\\r\\n box-sizing: inherit;\\r\\n &:before,\\r\\n &:after {\\r\\n content: ' ';\\r\\n display: table;\\r\\n clear: left;\\r\\n }\\r\\n @media only screen and (max-width: 1083px) {\\r\\n padding-left: 12px;\\r\\n }\\r\\n .c-heading-4 {\\r\\n color: #616161;\\r\\n word-break: break-word;\\r\\n font-size: 15px;\\r\\n line-height: 20px;\\r\\n padding: 36px 0 4px;\\r\\n font-weight: 600;\\r\\n }\\r\\n .c-uhff-nav-row {\\r\\n .c-uhff-nav-group {\\r\\n display: block;\\r\\n float: left;\\r\\n min-height: 1px;\\r\\n vertical-align: text-top;\\r\\n padding: 0 12px;\\r\\n width: 100%;\\r\\n zoom: 1;\\r\\n &:first-child {\\r\\n padding-left: 0;\\r\\n @media only screen and (max-width: 1083px) {\\r\\n padding-left: 12px;\\r\\n }\\r\\n }\\r\\n @media only screen and (min-width: 540px) and (max-width: 1082px) {\\r\\n width: 33.33333%;\\r\\n }\\r\\n @media only screen and (min-width: 1083px) {\\r\\n width: 16.6666666667%;\\r\\n }\\r\\n ul.c-list.f-bare {\\r\\n font-size: 11px;\\r\\n line-height: 16px;\\r\\n margin-top: 0;\\r\\n margin-bottom: 0;\\r\\n padding-left: 0;\\r\\n list-style-type: none;\\r\\n li {\\r\\n word-break: break-word;\\r\\n padding: 8px 0;\\r\\n margin: 0;\\r\\n }\\r\\n }\\r\\n }\\r\\n }\\r\\n}\\r\\n.c-uhff-base {\\r\\n background: #f2f2f2;\\r\\n margin: 0 auto;\\r\\n max-width: calc(1600px + 10%);\\r\\n padding: 30px 5% 16px;\\r\\n &:before,\\r\\n &:after {\\r\\n content: ' ';\\r\\n display: table;\\r\\n }\\r\\n &:after {\\r\\n clear: both;\\r\\n }\\r\\n a.c-uhff-ccpa {\\r\\n font-size: 11px;\\r\\n line-height: 16px;\\r\\n float: left;\\r\\n margin: 3px 0;\\r\\n }\\r\\n a.c-uhff-ccpa:hover {\\r\\n text-decoration: underline;\\r\\n }\\r\\n ul.c-list {\\r\\n font-size: 11px;\\r\\n line-height: 16px;\\r\\n float: right;\\r\\n margin: 3px 0;\\r\\n color: #616161;\\r\\n li {\\r\\n padding: 0 24px 4px 0;\\r\\n display: inline-block;\\r\\n }\\r\\n }\\r\\n .c-list.f-bare {\\r\\n padding-left: 0;\\r\\n list-style-type: none;\\r\\n }\\r\\n @media only screen and (max-width: 1083px) {\\r\\n display: flex;\\r\\n flex-wrap: wrap;\\r\\n padding: 30px 24px 16px;\\r\\n }\\r\\n}\\r\\n\\r\\n.social-share {\\r\\n position: fixed;\\r\\n top: 60%;\\r\\n transform: translateY(-50%);\\r\\n left: 0;\\r\\n z-index: 1000;\\r\\n}\\r\\n\\r\\n.sharing-options {\\r\\n list-style: none;\\r\\n padding: 0;\\r\\n margin: 0;\\r\\n display: block;\\r\\n flex-direction: column;\\r\\n background-color: white;\\r\\n width: 50px;\\r\\n border-radius: 0px 7px 7px 0px;\\r\\n}\\r\\n.linkedin-icon {\\r\\n border-top-right-radius: 7px;\\r\\n}\\r\\n.linkedin-icon:hover {\\r\\n border-radius: 0;\\r\\n}\\r\\n\\r\\n.social-share-email-image:hover {\\r\\n border-radius: 0;\\r\\n}\\r\\n\\r\\n.social-link-footer:hover .linkedin-icon {\\r\\n border-radius: 0;\\r\\n}\\r\\n.social-link-footer:hover .social-share-email-image {\\r\\n border-radius: 0;\\r\\n}\\r\\n\\r\\n.social-link-footer img {\\r\\n width: 30px;\\r\\n height: auto;\\r\\n transition: filter 0.3s ease;\\r\\n}\\r\\n\\r\\n.social-share-list {\\r\\n width: 50px;\\r\\n}\\r\\n.social-share-rss-image {\\r\\n width: 30px;\\r\\n height: auto;\\r\\n transition: filter 0.3s ease;\\r\\n}\\r\\n.sharing-options li {\\r\\n width: 50px;\\r\\n height: 50px;\\r\\n padding: 8px;\\r\\n box-sizing: border-box;\\r\\n border: 2px solid white;\\r\\n display: inline-block;\\r\\n text-align: center;\\r\\n opacity: 1;\\r\\n visibility: visible;\\r\\n transition: border 0.3s ease; /\* Smooth transition effect \*/\\r\\n border-left: none;\\r\\n border-bottom: none; /\* Apply bottom border to only last item \*/\\r\\n}\\r\\n\\r\\n.social-share-list-linkedin {\\r\\n background-color: #0474b4;\\r\\n border-top-right-radius: 5px; /\* Rounded top right corner of first item\*/\\r\\n}\\r\\n.social-share-list-facebook {\\r\\n background-color: #3c5c9c;\\r\\n}\\r\\n.social-share-list-xicon {\\r\\n background-color: #000;\\r\\n}\\r\\n.social-share-list-reddit {\\r\\n background-color: #fc4404;\\r\\n}\\r\\n.social-share-list-bluesky {\\r\\n background-color: #f0f2f5;\\r\\n}\\r\\n.social-share-list-rss {\\r\\n background-color: #ec7b1c;\\r\\n}\\r\\n.social-share-list-mail {\\r\\n background-color: #848484;\\r\\n border-bottom-right-radius: 5px; /\* Rounded bottom right corner of last item\*/\\r\\n}\\r\\n.sharing-options li.social-share-list-mail {\\r\\n border-bottom: 2px solid white; /\* Add bottom border only to the last item \*/\\r\\n height: 52px; /\* Increase last child height to make in align with the hover label \*/\\r\\n}\\r\\n.x-icon {\\r\\n filter: invert(100%);\\r\\n transition: filter 0.3s ease;\\r\\n width: 20px !important;\\r\\n height: auto;\\r\\n padding-top: 5px !important;\\r\\n}\\r\\n.bluesky-icon {\\r\\n filter: invert(20%) sepia(100%) saturate(3000%) hue-rotate(180deg);\\r\\n transition: filter 0.3s ease;\\r\\n padding-top: 5px !important;\\r\\n width: 25px !important;\\r\\n}\\r\\n\\r\\n.share-icon {\\r\\n border: 2px solid transparent;\\r\\n display: inline-block;\\r\\n position: relative;\\r\\n}\\r\\n\\r\\n.sharing-options li:hover {\\r\\n border: 2px solid white;\\r\\n border-left: none;\\r\\n border-bottom: none;\\r\\n border-radius: 0px;\\r\\n}\\r\\n.sharing-options li.social-share-list-mail:hover {\\r\\n border-bottom: 2px solid white; /\* Add bottom border only to the last item \*/\\r\\n}\\r\\n\\r\\n.sharing-options li:hover .label {\\r\\n opacity: 1;\\r\\n visibility: visible;\\r\\n border: 2px solid white;\\r\\n box-sizing: border-box;\\r\\n border-left: none;\\r\\n}\\r\\n\\r\\n.label {\\r\\n position: absolute;\\r\\n left: 100%;\\r\\n white-space: nowrap;\\r\\n opacity: 0;\\r\\n visibility: hidden;\\r\\n transition: all 0.2s ease;\\r\\n color: white;\\r\\n border-radius: 0 10 0 10px;\\r\\n top: 50%;\\r\\n transform: translateY(-50%);\\r\\n height: 52px;\\r\\n display: flex;\\r\\n align-items: center;\\r\\n justify-content: center;\\r\\n padding: 10px 12px 15px 8px;\\r\\n border: 2px solid white;\\r\\n}\\r\\n.linkedin {\\r\\n background-color: #0474b4;\\r\\n border-top-right-radius: 5px; /\* Rounded top right corner of first item\*/\\r\\n}\\r\\n.facebook {\\r\\n background-color: #3c5c9c;\\r\\n}\\r\\n.twitter {\\r\\n background-color: black;\\r\\n color: white;\\r\\n}\\r\\n.reddit {\\r\\n background-color: #fc4404;\\r\\n}\\r\\n.mail {\\r\\n background-color: #848484;\\r\\n border-bottom-right-radius: 5px; /\* Rounded bottom right corner of last item\*/\\r\\n}\\r\\n.bluesky {\\r\\n background-color: #f0f2f5;\\r\\n color: black;\\r\\n}\\r\\n.rss {\\r\\n background-color: #ec7b1c;\\r\\n}\\r\\n\\r\\n@media (max-width: 991px) {\\r\\n .social-share {\\r\\n display: none;\\r\\n }\\r\\n}\\r\\n","texts":{"New tab":"What's New","New 1":"Surface Laptop Studio 2","New 2":"Surface Laptop Go 3","New 3":"Surface Pro 9","New 4":"Surface Laptop 5","New 5":"Surface Studio 2+","New 6":"Copilot in Windows","New 7":"Microsoft 365","New 8":"Windows 11 apps","Store tab":"Microsoft Store","Store 1":"Account Profile","Store 2":"Download Center","Store 3":"Microsoft Store Support","Store 4":"Returns","Store 5":"Order tracking","Store 6":"Certified Refurbished","Store 7":"Microsoft Store Promise","Store 8":"Flexible Payments","Education tab":"Education","Edu 1":"Microsoft in education","Edu 2":"Devices for education","Edu 3":"Microsoft Teams for Education","Edu 4":"Microsoft 365 Education","Edu 5":"How to buy for your school","Edu 6":"Educator Training and development","Edu 7":"Deals for students and parents","Edu 8":"Azure for students","Business tab":"Business","Bus 1":"Microsoft Cloud","Bus 2":"Microsoft Security","Bus 3":"Dynamics 365","Bus 4":"Microsoft 365","Bus 5":"Microsoft Power Platform","Bus 6":"Microsoft Teams","Bus 7":"Microsoft Industry","Bus 8":"Small Business","Developer tab":"Developer & IT","Dev 1":"Azure","Dev 2":"Developer Center","Dev 3":"Documentation","Dev 4":"Microsoft Learn","Dev 5":"Microsoft Tech Community","Dev 6":"Azure Marketplace","Dev 7":"AppSource","Dev 8":"Visual Studio","Company tab":"Company","Com 1":"Careers","Com 2":"About Microsoft","Com 3":"Company News","Com 4":"Privacy at Microsoft","Com 5":"Investors","Com 6":"Diversity and inclusion","Com 7":"Accessiblity","Com 8":"Sustainibility"},"defaults":{"config":{"applicablePages":\[\],"description":"The Microsoft Footer","fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"components":\[{"id":"custom.widget.MicrosoftFooter","form":null,"config":null,"props":\[\],"\_\_typename":"Component"}\],"grouping":"CUSTOM","\_\_typename":"ComponentTemplate"},"properties":{"config":{"applicablePages":\[\],"description":"The Microsoft Footer","fetchedContent":null,"\_\_typename":"ComponentConfiguration"},"props":\[\],"\_\_typename":"ComponentProperties"},"form":null,"\_\_typename":"Component","localOverride":false},"globalCss":{"css":".custom\_widget\_MicrosoftFooter\_context-uhf\_1w55e\_1 {\\r\\n min-width: 17.5rem;\\r\\n font-size: 0.9375rem;\\r\\n box-sizing: border-box;\\r\\n -ms-text-size-adjust: 100%;\\r\\n -webkit-text-size-adjust: 100%;\\r\\n & \*,\\r\\n & \*:before,\\r\\n & \*:after {\\r\\n box-sizing: inherit;\\r\\n }\\r\\n a.custom\_widget\_MicrosoftFooter\_c-uhff-link\_1w55e\_23 {\\r\\n color: #616161;\\r\\n word-break: break-word;\\r\\n text-decoration: none;\\r\\n }\\r\\n &a:link,\\r\\n &a:focus,\\r\\n &a:hover,\\r\\n &a:active,\\r\\n &a:visited {\\r\\n text-decoration: none;\\r\\n color: inherit;\\r\\n }\\r\\n & div {\\r\\n font-family: 'Segoe UI', SegoeUI, 'Helvetica Neue', Helvetica, Arial, sans-serif;\\r\\n }\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_c-uhff\_1w55e\_23 {\\r\\n background: #f2f2f2;\\r\\n margin: -1.5625;\\r\\n width: auto;\\r\\n height: auto;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_c-uhff-nav\_1w55e\_69 {\\r\\n margin: 0 auto;\\r\\n max-width: calc(100rem + 10%);\\r\\n padding: 0 5%;\\r\\n box-sizing: inherit;\\r\\n &:before,\\r\\n &:after {\\r\\n content: ' ';\\r\\n display: table;\\r\\n clear: left;\\r\\n }\\r\\n @media only screen and (max-width: 1083px) {\\r\\n padding-left: 0.75rem;\\r\\n }\\r\\n .custom\_widget\_MicrosoftFooter\_c-heading-4\_1w55e\_97 {\\r\\n color: #616161;\\r\\n word-break: break-word;\\r\\n font-size: 0.9375rem;\\r\\n line-height: 1.25rem;\\r\\n padding: 2.25rem 0 0.25rem;\\r\\n font-weight: 600;\\r\\n }\\r\\n .custom\_widget\_MicrosoftFooter\_c-uhff-nav-row\_1w55e\_113 {\\r\\n .custom\_widget\_MicrosoftFooter\_c-uhff-nav-group\_1w55e\_115 {\\r\\n display: block;\\r\\n float: left;\\r\\n min-height: 0.0625rem;\\r\\n vertical-align: text-top;\\r\\n padding: 0 0.75rem;\\r\\n width: 100%;\\r\\n zoom: 1;\\r\\n &:first-child {\\r\\n padding-left: 0;\\r\\n @media only screen and (max-width: 1083px) {\\r\\n padding-left: 0.75rem;\\r\\n }\\r\\n }\\r\\n @media only screen and (min-width: 540px) and (max-width: 1082px) {\\r\\n width: 33.33333%;\\r\\n }\\r\\n @media only screen and (min-width: 1083px) {\\r\\n width: 16.6666666667%;\\r\\n }\\r\\n ul.custom\_widget\_MicrosoftFooter\_c-list\_1w55e\_155.custom\_widget\_MicrosoftFooter\_f-bare\_1w55e\_155 {\\r\\n font-size: 0.6875rem;\\r\\n line-height: 1rem;\\r\\n margin-top: 0;\\r\\n margin-bottom: 0;\\r\\n padding-left: 0;\\r\\n list-style-type: none;\\r\\n li {\\r\\n word-break: break-word;\\r\\n padding: 0.5rem 0;\\r\\n margin: 0;\\r\\n }\\r\\n }\\r\\n }\\r\\n }\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_c-uhff-base\_1w55e\_187 {\\r\\n background: #f2f2f2;\\r\\n margin: 0 auto;\\r\\n max-width: calc(100rem + 10%);\\r\\n padding: 1.875rem 5% 1rem;\\r\\n &:before,\\r\\n &:after {\\r\\n content: ' ';\\r\\n display: table;\\r\\n }\\r\\n &:after {\\r\\n clear: both;\\r\\n }\\r\\n a.custom\_widget\_MicrosoftFooter\_c-uhff-ccpa\_1w55e\_213 {\\r\\n font-size: 0.6875rem;\\r\\n line-height: 1rem;\\r\\n float: left;\\r\\n margin: 0.1875rem 0;\\r\\n }\\r\\n a.custom\_widget\_MicrosoftFooter\_c-uhff-ccpa\_1w55e\_213:hover {\\r\\n text-decoration: underline;\\r\\n }\\r\\n ul.custom\_widget\_MicrosoftFooter\_c-list\_1w55e\_155 {\\r\\n font-size: 0.6875rem;\\r\\n line-height: 1rem;\\r\\n float: right;\\r\\n margin: 0.1875rem 0;\\r\\n color: #616161;\\r\\n li {\\r\\n padding: 0 1.5rem 0.25rem 0;\\r\\n display: inline-block;\\r\\n }\\r\\n }\\r\\n .custom\_widget\_MicrosoftFooter\_c-list\_1w55e\_155.custom\_widget\_MicrosoftFooter\_f-bare\_1w55e\_155 {\\r\\n padding-left: 0;\\r\\n list-style-type: none;\\r\\n }\\r\\n @media only screen and (max-width: 1083px) {\\r\\n display: flex;\\r\\n flex-wrap: wrap;\\r\\n padding: 1.875rem 1.5rem 1rem;\\r\\n }\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share\_1w55e\_275 {\\r\\n position: fixed;\\r\\n top: 60%;\\r\\n transform: translateY(-50%);\\r\\n left: 0;\\r\\n z-index: 1000;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291 {\\r\\n list-style: none;\\r\\n padding: 0;\\r\\n margin: 0;\\r\\n display: block;\\r\\n flex-direction: column;\\r\\n background-color: white;\\r\\n width: 3.125rem;\\r\\n border-radius: 0 0.4375rem 0.4375rem 0;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_linkedin-icon\_1w55e\_311 {\\r\\n border-top-right-radius: 7px;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_linkedin-icon\_1w55e\_311:hover {\\r\\n border-radius: 0;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-email-image\_1w55e\_325:hover {\\r\\n border-radius: 0;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-link-footer\_1w55e\_333:hover .custom\_widget\_MicrosoftFooter\_linkedin-icon\_1w55e\_311 {\\r\\n border-radius: 0;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-link-footer\_1w55e\_333:hover .custom\_widget\_MicrosoftFooter\_social-share-email-image\_1w55e\_325 {\\r\\n border-radius: 0;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-link-footer\_1w55e\_333 img {\\r\\n width: 1.875rem;\\r\\n height: auto;\\r\\n transition: filter 0.3s ease;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list\_1w55e\_359 {\\r\\n width: 3.125rem;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-rss-image\_1w55e\_365 {\\r\\n width: 1.875rem;\\r\\n height: auto;\\r\\n transition: filter 0.3s ease;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291 li {\\r\\n width: 3.125rem;\\r\\n height: 3.125rem;\\r\\n padding: 0.5rem;\\r\\n box-sizing: border-box;\\r\\n border: 2px solid white;\\r\\n display: inline-block;\\r\\n text-align: center;\\r\\n opacity: 1;\\r\\n visibility: visible;\\r\\n transition: border 0.3s ease; /\* Smooth transition effect \*/\\r\\n border-left: none;\\r\\n border-bottom: none; /\* Apply bottom border to only last item \*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-linkedin\_1w55e\_405 {\\r\\n background-color: #0474b4;\\r\\n border-top-right-radius: 5px; /\* Rounded top right corner of first item\*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-facebook\_1w55e\_413 {\\r\\n background-color: #3c5c9c;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-xicon\_1w55e\_419 {\\r\\n background-color: #000;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-reddit\_1w55e\_425 {\\r\\n background-color: #fc4404;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-bluesky\_1w55e\_431 {\\r\\n background-color: #f0f2f5;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-rss\_1w55e\_437 {\\r\\n background-color: #ec7b1c;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_social-share-list-mail\_1w55e\_443 {\\r\\n background-color: #848484;\\r\\n border-bottom-right-radius: 5px; /\* Rounded bottom right corner of last item\*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291 li.custom\_widget\_MicrosoftFooter\_social-share-list-mail\_1w55e\_443 {\\r\\n border-bottom: 2px solid white; /\* Add bottom border only to the last item \*/\\r\\n height: 3.25rem; /\* Increase last child height to make in align with the hover label \*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_x-icon\_1w55e\_459 {\\r\\n filter: invert(100%);\\r\\n transition: filter 0.3s ease;\\r\\n width: 1.25rem !important;\\r\\n height: auto;\\r\\n padding-top: 0.3125rem !important;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_bluesky-icon\_1w55e\_473 {\\r\\n filter: invert(20%) sepia(100%) saturate(3000%) hue-rotate(180deg);\\r\\n transition: filter 0.3s ease;\\r\\n padding-top: 0.3125rem !important;\\r\\n width: 1.5625rem !important;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_share-icon\_1w55e\_487 {\\r\\n border: 2px solid transparent;\\r\\n display: inline-block;\\r\\n position: relative;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291 li:hover {\\r\\n border: 2px solid white;\\r\\n border-left: none;\\r\\n border-bottom: none;\\r\\n border-radius: 0;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291 li.custom\_widget\_MicrosoftFooter\_social-share-list-mail\_1w55e\_443:hover {\\r\\n border-bottom: 2px solid white; /\* Add bottom border only to the last item \*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291 li:hover .custom\_widget\_MicrosoftFooter\_label\_1w55e\_519 {\\r\\n opacity: 1;\\r\\n visibility: visible;\\r\\n border: 2px solid white;\\r\\n box-sizing: border-box;\\r\\n border-left: none;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_label\_1w55e\_519 {\\r\\n position: absolute;\\r\\n left: 100%;\\r\\n white-space: nowrap;\\r\\n opacity: 0;\\r\\n visibility: hidden;\\r\\n transition: all 0.2s ease;\\r\\n color: white;\\r\\n border-radius: 0 10 0 0.625rem;\\r\\n top: 50%;\\r\\n transform: translateY(-50%);\\r\\n height: 3.25rem;\\r\\n display: flex;\\r\\n align-items: center;\\r\\n justify-content: center;\\r\\n padding: 0.625rem 0.75rem 0.9375rem 0.5rem;\\r\\n border: 2px solid white;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_linkedin\_1w55e\_311 {\\r\\n background-color: #0474b4;\\r\\n border-top-right-radius: 5px; /\* Rounded top right corner of first item\*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_facebook\_1w55e\_579 {\\r\\n background-color: #3c5c9c;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_twitter\_1w55e\_585 {\\r\\n background-color: black;\\r\\n color: white;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_reddit\_1w55e\_593 {\\r\\n background-color: #fc4404;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_mail\_1w55e\_599 {\\r\\n background-color: #848484;\\r\\n border-bottom-right-radius: 5px; /\* Rounded bottom right corner of last item\*/\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_bluesky\_1w55e\_473 {\\r\\n background-color: #f0f2f5;\\r\\n color: black;\\r\\n}\\r\\n.custom\_widget\_MicrosoftFooter\_rss\_1w55e\_615 {\\r\\n background-color: #ec7b1c;\\r\\n}\\r\\n@media (max-width: 991px) {\\r\\n .custom\_widget\_MicrosoftFooter\_social-share\_1w55e\_275 {\\r\\n display: none;\\r\\n }\\r\\n}\\r\\n","tokens":{"context-uhf":"custom\_widget\_MicrosoftFooter\_context-uhf\_1w55e\_1","c-uhff-link":"custom\_widget\_MicrosoftFooter\_c-uhff-link\_1w55e\_23","c-uhff":"custom\_widget\_MicrosoftFooter\_c-uhff\_1w55e\_23","c-uhff-nav":"custom\_widget\_MicrosoftFooter\_c-uhff-nav\_1w55e\_69","c-heading-4":"custom\_widget\_MicrosoftFooter\_c-heading-4\_1w55e\_97","c-uhff-nav-row":"custom\_widget\_MicrosoftFooter\_c-uhff-nav-row\_1w55e\_113","c-uhff-nav-group":"custom\_widget\_MicrosoftFooter\_c-uhff-nav-group\_1w55e\_115","c-list":"custom\_widget\_MicrosoftFooter\_c-list\_1w55e\_155","f-bare":"custom\_widget\_MicrosoftFooter\_f-bare\_1w55e\_155","c-uhff-base":"custom\_widget\_MicrosoftFooter\_c-uhff-base\_1w55e\_187","c-uhff-ccpa":"custom\_widget\_MicrosoftFooter\_c-uhff-ccpa\_1w55e\_213","social-share":"custom\_widget\_MicrosoftFooter\_social-share\_1w55e\_275","sharing-options":"custom\_widget\_MicrosoftFooter\_sharing-options\_1w55e\_291","linkedin-icon":"custom\_widget\_MicrosoftFooter\_linkedin-icon\_1w55e\_311","social-share-email-image":"custom\_widget\_MicrosoftFooter\_social-share-email-image\_1w55e\_325","social-link-footer":"custom\_widget\_MicrosoftFooter\_social-link-footer\_1w55e\_333","social-share-list":"custom\_widget\_MicrosoftFooter\_social-share-list\_1w55e\_359","social-share-rss-image":"custom\_widget\_MicrosoftFooter\_social-share-rss-image\_1w55e\_365","social-share-list-linkedin":"custom\_widget\_MicrosoftFooter\_social-share-list-linkedin\_1w55e\_405","social-share-list-facebook":"custom\_widget\_MicrosoftFooter\_social-share-list-facebook\_1w55e\_413","social-share-list-xicon":"custom\_widget\_MicrosoftFooter\_social-share-list-xicon\_1w55e\_419","social-share-list-reddit":"custom\_widget\_MicrosoftFooter\_social-share-list-reddit\_1w55e\_425","social-share-list-bluesky":"custom\_widget\_MicrosoftFooter\_social-share-list-bluesky\_1w55e\_431","social-share-list-rss":"custom\_widget\_MicrosoftFooter\_social-share-list-rss\_1w55e\_437","social-share-list-mail":"custom\_widget\_MicrosoftFooter\_social-share-list-mail\_1w55e\_443","x-icon":"custom\_widget\_MicrosoftFooter\_x-icon\_1w55e\_459","bluesky-icon":"custom\_widget\_MicrosoftFooter\_bluesky-icon\_1w55e\_473","share-icon":"custom\_widget\_MicrosoftFooter\_share-icon\_1w55e\_487","label":"custom\_widget\_MicrosoftFooter\_label\_1w55e\_519","linkedin":"custom\_widget\_MicrosoftFooter\_linkedin\_1w55e\_311","facebook":"custom\_widget\_MicrosoftFooter\_facebook\_1w55e\_579","twitter":"custom\_widget\_MicrosoftFooter\_twitter\_1w55e\_585","reddit":"custom\_widget\_MicrosoftFooter\_reddit\_1w55e\_593","mail":"custom\_widget\_MicrosoftFooter\_mail\_1w55e\_599","bluesky":"custom\_widget\_MicrosoftFooter\_bluesky\_1w55e\_473","rss":"custom\_widget\_MicrosoftFooter\_rss\_1w55e\_615"}},"form":null},"localOverride":false},"CachedAsset:text:en\_US-components/community/Breadcrumb-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/community/Breadcrumb-1763103177988","value":{"navLabel":"Breadcrumbs","dropdown":"Additional parent page navigation"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageBanner-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageBanner-1763103177988","value":{"messageMarkedAsSpam":"This post has been marked as spam","messageMarkedAsSpam@board:TKB":"This article has been marked as spam","messageMarkedAsSpam@board:BLOG":"This post has been marked as spam","messageMarkedAsSpam@board:FORUM":"This discussion has been marked as spam","messageMarkedAsSpam@board:OCCASION":"This event has been marked as spam","messageMarkedAsSpam@board:IDEA":"This idea has been marked as spam","manageSpam":"Manage Spam","messageMarkedAsAbuse":"This post has been marked as abuse","messageMarkedAsAbuse@board:TKB":"This article has been marked as abuse","messageMarkedAsAbuse@board:BLOG":"This post has been marked as abuse","messageMarkedAsAbuse@board:FORUM":"This discussion has been marked as abuse","messageMarkedAsAbuse@board:OCCASION":"This event has been marked as abuse","messageMarkedAsAbuse@board:IDEA":"This idea has been marked as abuse","preModCommentAuthorText":"This comment will be published as soon as it is approved","preModCommentModeratorText":"This comment is awaiting moderation","messageMarkedAsOther":"This post has been rejected due to other reasons","messageMarkedAsOther@board:TKB":"This article has been rejected due to other reasons","messageMarkedAsOther@board:BLOG":"This post has been rejected due to other reasons","messageMarkedAsOther@board:FORUM":"This discussion has been rejected due to other reasons","messageMarkedAsOther@board:OCCASION":"This event has been rejected due to other reasons","messageMarkedAsOther@board:IDEA":"This idea has been rejected due to other reasons","messageArchived":"This post was archived on {date}","relatedUrl":"View Related Content","relatedContentText":"Showing related content","archivedContentLink":"View Archived Content"},"localOverride":false},"Category:category:Exchange":{"\_\_typename":"Category","id":"category:Exchange","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Outlook":{"\_\_typename":"Category","id":"category:Outlook","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Community-Info-Center":{"\_\_typename":"Category","id":"category:Community-Info-Center","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:EducationSector":{"\_\_typename":"Category","id":"category:EducationSector","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:DrivingAdoption":{"\_\_typename":"Category","id":"category:DrivingAdoption","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Azure":{"\_\_typename":"Category","id":"category:Azure","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Windows-Server":{"\_\_typename":"Category","id":"category:Windows-Server","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:MicrosoftTeams":{"\_\_typename":"Category","id":"category:MicrosoftTeams","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:PublicSector":{"\_\_typename":"Category","id":"category:PublicSector","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:microsoft365":{"\_\_typename":"Category","id":"category:microsoft365","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:IoT":{"\_\_typename":"Category","id":"category:IoT","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:HealthcareAndLifeSciences":{"\_\_typename":"Category","id":"category:HealthcareAndLifeSciences","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:ITOpsTalk":{"\_\_typename":"Category","id":"category:ITOpsTalk","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:MicrosoftMechanics":{"\_\_typename":"Category","id":"category:MicrosoftMechanics","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:MicrosoftforNonprofits":{"\_\_typename":"Category","id":"category:MicrosoftforNonprofits","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:PartnerCommunity":{"\_\_typename":"Category","id":"category:PartnerCommunity","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Microsoft365Copilot":{"\_\_typename":"Category","id":"category:Microsoft365Copilot","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Windows":{"\_\_typename":"Category","id":"category:Windows","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:Content\_Management":{"\_\_typename":"Category","id":"category:Content\_Management","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:CommunityNewsDesk":{"\_\_typename":"Category","id":"category:CommunityNewsDesk","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:microsoft-learn-for-educators":{"\_\_typename":"Category","id":"category:microsoft-learn-for-educators","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:mvp":{"\_\_typename":"Category","id":"category:mvp","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:microsoftintune":{"\_\_typename":"Category","id":"category:microsoftintune","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:microsoft-global-community-initiative":{"\_\_typename":"Category","id":"category:microsoft-global-community-initiative","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:usergroups":{"\_\_typename":"Category","id":"category:usergroups","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Category:category:skills-hub":{"\_\_typename":"Category","id":"category:skills-hub","categoryPolicies":{"\_\_typename":"CategoryPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"Blog:board:skills-hub-blog":{"\_\_typename":"Blog","id":"board:skills-hub-blog","blogPolicies":{"\_\_typename":"BlogPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}},"boardPolicies":{"\_\_typename":"BoardPolicies","canReadNode":{"\_\_typename":"PolicyResult","failureReason":null}}},"CachedAsset:text:en\_US-components/community/Navbar-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/community/Navbar-1763103177988","value":{"community":"Community Home","inbox":"Inbox","manageContent":"Manage Content","tos":"Terms of Service","forgotPassword":"Forgot Password","themeEditor":"Theme Editor","edit":"Edit Navigation Bar","skipContent":"Skip to content","gxcuf89792":"Tech Community","windows-server":"Windows Server","ms-learn-ext-security":"Microsoft Security","Common\_Enntvz-i-t-ops-talk-link":"ITOps Talk","education-sector":"Education Sector","Common-external-link-9":"Microsoft 365","Common-external-link-8":"Dynamics 365","Common-external-link-7":"Skilling Room Directory","Common-external-link-6":"Events","Common-external-link-5":"Blogs","Common-external-link-4":"View All","Common-gxcuf89792-community":"Community","Common-external-link-3":"Topics","microsoft365":"Microsoft 365","Common\_Enntvz-community-news-desk-link":"Community News Desk","Common\_Enntvz-azure-link":"Azure","Common-community-info-center-link":"Lounge","azure":"Azure","Common\_Enntvz-windows-link":"Windows","Common\_Enntvz-education-sector-link":"Education Sector","Common-windows-server-link":"Windows Server","products-link":"Products","Common\_Enntvz-partner-community-link":"Microsoft Partner Community","Common-external-link-2":"View All","community-hub-link":"Community Hubs","Common-mvp-link":"Microsoft MVP Program","community-info-center":"Lounge","microsoft-endpoint-manager":"Microsoft Intune","startupsat-microsoft":"Startups at Microsoft","ms-learn-ext-azure":"Azure","Common\_Enntvz-content\_management-link":"Content Management","ms-learn-ext-github":"Github","Common-microsoft365-link":"Microsoft 365","Common-i-t-ops-talk-link":"ITOps Talk","Common\_Enntvz-view-all-products-link":"View All","Common-microsoft-global-community-initiative-link":"Microsoft Global Community Initiative (MGCI)","all-events-link":"Events","Common\_Enntvz-microsoft-learn-for-educators-link":"Microsoft Learn for Educators","Common-external-link":"Community Hubs","Common-partner-community-link":"Microsoft Partner Community","Common-microsoft-learn-for-educators-link":"Microsoft Learn for Educators","Common\_Enntvz-microsoft-teams-link":"Microsoft Teams","driving-adoption":"Driving Adoption","Common-healthcare-and-life-sciences-link":"Healthcare and Life Sciences","planner":"Outlook","Common\_Enntvz-exchange-link":"Exchange","healthcare-and-life-sciences":"Healthcare and Life Sciences","Common-external-link-10":"View All","Common-driving-adoption-link":"Driving Adoption","ms-learn-ext-pp":"Power Platform","Common\_Enntvz-windows-server-link":"Windows Server","Common-io-t-link":"Internet of Things (IoT)","Skills-Hub":"Skills Hub","microsoft-teams":"Microsoft Teams","Common-outlook-link":"Outlook","Common\_Enntvz-public-sector-link":"Public Sector","Common-windows-link":"Windows","all-blogs-link":"Blogs","communities":"Products","Common\_Enntvz-usergroups-link":"User Groups","Common\_Enntvz-microsoft-global-community-initiative-link":"Microsoft Global Community Initiative (MGCI)","Skills-Hub-link":"Community","Common\_Enntvz-io-t-link":"Internet of Things (IoT)","ms-learn-ext-m365":"Microsoft 365","Common\_Enntvz-microsoft-mechanics-link":"Microsoft Mechanics","partner-community":"Microsoft Partner Community","Common-microsoft-mechanics-link":"Microsoft Mechanics","Common\_Enntvz-healthcare-and-life-sciences-link":"Healthcare and Life Sciences","microsoft-mechanics":"Microsoft Mechanics","Common-microsoft-security-link":"Microsoft Security","Common-education-sector-link":"Education Sector","Skills-Hub-Blog":"Blog","i-t-ops-talk":"ITOps Talk","microsoft-securityand-compliance":"Microsoft Security","Common\_Enntvz-microsoftintune-link":"Microsoft Intune","Common-azure-link":"Azure","Common-microsoftintune-link":"Microsoft Intune","Common\_Enntvz-view-all-topics-link":"View All","Common-usergroups-link":"User Groups","Common-public-sector-link":"Public Sector","Common\_Enntvz-microsoft-security-link":"Microsoft Security","Common\_Enntvz-outlook-link":"Outlook","Common\_Enntvz-mvp-link":"Microsoft MVP Program","exchange":"Exchange","topics-link":"Topics","io-t":"Internet of Things (IoT)","Common-microsoft365-copilot-link":"Microsoft 365 Copilot","Common-microsoft-teams-link":"Microsoft Teams","s-m-b":"Nonprofit Community","Common\_Enntvz-community-info-center-link":"Lounge","Common\_Enntvz-microsoft365-copilot-link":"Microsoft 365 Copilot","Common\_Enntvz-microsoftfor-nonprofits-link":"Nonprofit Community","Common\_Enntvz-microsoft365-link":"Microsoft 365","Common-content\_management-link":"Content Management","ms-learn-ext-teams":"Teams","s-q-l-server":"Content Management","products-services":"Products","Common-community-news-desk-link":"Community News Desk","ms-learn-ext-LD":"Skilling Room Directory","Common-exchange-link":"Exchange","Common-gxcuf89792-link":"Tech Community","windows":"Windows","public-sector":"Public Sector","Common\_Enntvz-driving-adoption-link":"Driving Adoption","Common-microsoftfor-nonprofits-link":"Nonprofit Community","ms-learn-ext-net":".NET","ms-learn-ext-dynamics":"Dynamics 365","a-i":"AI and Machine Learning","outlook":"Microsoft 365 Copilot"},"localOverride":false},"CachedAsset:text:en\_US-components/community/NavbarHamburgerDropdown-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/community/NavbarHamburgerDropdown-1763103177988","value":{"hamburgerLabel":"Side Menu"},"localOverride":false},"CachedAsset:text:en\_US-components/community/BrandLogo-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/community/BrandLogo-1763103177988","value":{"logoAlt":"Khoros","themeLogoAlt":"Brand Logo"},"localOverride":false},"CachedAsset:text:en\_US-components/community/NavbarTextLinks-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/community/NavbarTextLinks-1763103177988","value":{"more":"More"},"localOverride":false},"CachedAsset:text:en\_US-components/search/SpotlightSearchIcon-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/search/SpotlightSearchIcon-1763103177988","value":{"search":"Search"},"localOverride":false},"CachedAsset:text:en\_US-components/authentication/AuthenticationLink-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/authentication/AuthenticationLink-1763103177988","value":{"title.login":"Sign In","title.registration":"Register","title.forgotPassword":"Forgot Password","title.multiAuthLogin":"Sign In"},"localOverride":false},"CachedAsset:text:en\_US-components/nodes/NodeLink-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/nodes/NodeLink-1763103177988","value":{"place":"Place {name}"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageView/MessageViewStandard-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageView/MessageViewStandard-1763103177988","value":{"anonymous":"Anonymous","author":"{messageAuthorLogin}","authorBy":"{messageAuthorLogin}","board":"{messageBoardTitle}","replyToUser":" to {parentAuthor}","showMoreReplies":"Show More","replyText":"Reply","repliesText":"Replies","markedAsSolved":"Marked as Solution","messageStatus":"Status: ","statusChanged":"Status changed: {previousStatus} to {currentStatus}","statusAdded":"Status added: {status}","statusRemoved":"Status removed: {status}","labelExpand":"expand replies","labelCollapse":"collapse replies","unhelpfulReason.reason1":"Content is outdated","unhelpfulReason.reason2":"Article is missing information","unhelpfulReason.reason3":"Content is for a different Product","unhelpfulReason.reason4":"Doesn't match what I was searching for"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageReplyCallToAction-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageReplyCallToAction-1763103177988","value":{"leaveReply":"Leave a reply...","leaveReply@board:BLOG@message:root":"Leave a comment...","leaveReply@board:TKB@message:root":"Leave a comment...","leaveReply@board:IDEA@message:root":"Leave a comment...","leaveReply@board:OCCASION@message:root":"Leave a comment...","repliesTurnedOff.FORUM":"Replies are turned off for this topic","repliesTurnedOff.BLOG":"Comments are turned off for this topic","repliesTurnedOff.TKB":"Comments are turned off for this topic","repliesTurnedOff.IDEA":"Comments are turned off for this topic","repliesTurnedOff.OCCASION":"Comments are turned off for this topic","infoText":"Stop poking me!"},"localOverride":false},"CachedAsset:text:en\_US-components/community/NavbarDropdownToggle-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/community/NavbarDropdownToggle-1763103177988","value":{"ariaLabelClosed":"Press the down arrow to open the menu"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageCoverImage-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageCoverImage-1763103177988","value":{"coverImageTitle":"Cover Image"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/nodes/NodeTitle-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/nodes/NodeTitle-1763103177988","value":{"nodeTitle":"{nodeTitle, select, community {Community} other {{nodeTitle}}} "},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageTimeToRead-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageTimeToRead-1763103177988","value":{"minReadText":"{min} MIN READ"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageSubject-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageSubject-1763103177988","value":{"noSubject":"(no subject)"},"localOverride":false},"CachedAsset:text:en\_US-components/users/UserLink-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/users/UserLink-1763103177988","value":{"authorName":"View Profile: {author}","anonymous":"Anonymous"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/users/UserRank-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/users/UserRank-1763103177988","value":{"rankName":"{rankName}","userRank":"Author rank {rankName}"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageTime-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageTime-1763103177988","value":{"postTime":"Published: {time}","lastPublishTime":"Last Update: {time}","conversation.lastPostingActivityTime":"Last posting activity time: {time}","conversation.lastPostTime":"Last post time: {time}","moderationData.rejectTime":"Rejected time: {time}"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageBody-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageBody-1763103177988","value":{"showMessageBody":"Show More","mentionsErrorTitle":"{mentionsType, select, board {Board} user {User} message {Message} other {}} No Longer Available","mentionsErrorMessage":"The {mentionsType} you are trying to view has been removed from the community.","videoProcessing":"Video is being processed. Please try again in a few minutes.","bannerTitle":"Video provider requires cookies to play the video. Accept to continue or {url} it directly on the provider's site.","buttonTitle":"Accept","urlText":"watch"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageCustomFields-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageCustomFields-1763103177988","value":{"CustomField.default.label":"Value of {name}"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageRevision-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageRevision-1763103177988","value":{"lastUpdatedDatePublished":"{publishCount, plural, one{Published} other{Updated}} {date}","lastUpdatedDateDraft":"Created {date}","version":"Version {major}.{minor}"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/common/QueryHandler-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/common/QueryHandler-1763103177988","value":{"title":"Query Handler"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageReplyButton-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageReplyButton-1763103177988","value":{"repliesCount":"{count}","title":"Reply","title@board:BLOG@message:root":"Comment","title@board:TKB@message:root":"Comment","title@board:IDEA@message:root":"Comment","title@board:OCCASION@message:root":"Comment"},"localOverride":false},"CachedAsset:text:en\_US-components/messages/MessageAuthorBio-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/messages/MessageAuthorBio-1763103177988","value":{"sendMessage":"Send Message","actionMessage":"Follow this blog board to get notified when there's new activity","coAuthor":"CO-PUBLISHER","contributor":"CONTRIBUTOR","userProfile":"View Profile","iconlink":"Go to {name} {type}"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/users/UserAvatar-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/users/UserAvatar-1763103177988","value":{"altText":"{login}'s avatar","altTextGeneric":"User's avatar"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/ranks/UserRankLabel-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/ranks/UserRankLabel-1763103177988","value":{"altTitle":"Icon for {rankName} rank"},"localOverride":false},"CachedAsset:text:en\_US-components/tags/TagView/TagViewChip-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/tags/TagView/TagViewChip-1763103177988","value":{"tagLabelName":"Tag name {tagName}"},"localOverride":false},"CachedAsset:text:en\_US-components/users/UserRegistrationDate-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-components/users/UserRegistrationDate-1763103177988","value":{"noPrefix":"{date}","withPrefix":"Joined {date}"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/nodes/NodeAvatar-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/nodes/NodeAvatar-1763103177988","value":{"altTitle":"Node avatar for {nodeTitle}"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/nodes/NodeDescription-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/nodes/NodeDescription-1763103177988","value":{"description":"{description}"},"localOverride":false},"CachedAsset:text:en\_US-shared/client/components/nodes/NodeIcon-1763103177988":{"\_\_typename":"CachedAsset","id":"text:en\_US-shared/client/components/nodes/NodeIcon-1763103177988","value":{"contentType":"Content Type {style, select, FORUM {Forum} BLOG {Blog} TKB {Knowledge Base} IDEA {Ideas} OCCASION {Events} other {}} icon"},"localOverride":false}}}},"page":"/blogs/BlogMessagePage/BlogMessagePage","query":{"boardId":"microsoft-entra-blog","messageSubject":"whats-new-in-microsoft-entra---november-2024","messageId":"4253152"},"buildId":"Fim2A3PJIMYKovkKscO0v","runtimeConfig":{"buildInformationVisible":false,"logLevelApp":"info","logLevelMetrics":"info","surveysEnabled":true,"openTelemetry":{"clientEnabled":false,"configName":"o365","serviceVersion":"25.9.0","universe":"prod","collector":"http://localhost:4318","logLevel":"error","routeChangeAllowedTime":"5000","headers":"","enableDiagnostic":"false","maxAttributeValueLength":"4095"},"apolloDevToolsEnabled":false,"quiltLazyLoadThreshold":"3"},"isFallback":false,"isExperimentalCompile":false,"dynamicIds":\["components\_community\_Navbar\_NavbarWidget","components\_community\_Breadcrumb\_BreadcrumbWidget","components\_customComponent\_CustomComponent","components\_blogs\_BlogArticleWidget","components\_external\_components\_ExternalComponent","components\_messages\_MessageView\_MessageViewStandard","shared\_client\_components\_common\_List\_UnwrappedList","components\_tags\_TagView","components\_tags\_TagView\_TagViewChip","components\_customComponent\_CustomComponentContent\_TemplateContent"\],"appGip":true,"scriptLoader":\[{"id":"analytics","src":"https://techcommunity.microsoft.com/t5/s/gxcuf89792/pagescripts/1751476272000/analytics.js?page.id=BlogMessagePage&entity.id=board%3Amicrosoft-entra-blog&entity.id=message%3A4253152","strategy":"afterInteractive"}\]}