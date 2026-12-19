"""Additional opt-in preference controls; upstream definitions remain authoritative."""

from .basic_plist_locations import FileLocation
from .registry import Kind, Section, _t
from .tweak_classes import ExperimentalBooleanPlistTweak, HandoffPreferenceTweak, MobileGestaltTweak
from .tweak_classes import experimental_domain_boolean as _experimental_domain_boolean
from .tweak_names import TweakID


def _duo_limited_resizing():
    from .candidate_preferences import DuoLimitedResizingApp

    return DuoLimitedResizingApp()


def _keyboard_image_caching():
    from .tweak_classes import TriStateBooleanPlistTweak

    return TriStateBooleanPlistTweak(
        FileLocation.keyboardSettingsHomeDomain,
        "KeyboardCachingDisabled",
        on_value=False,
    )


def _system_setting(location, key, requested):
    from .tweak_classes import TriStateBooleanPlistTweak

    return TriStateBooleanPlistTweak(location, key, on_value=requested)


SPECS = (
    _t(
        TweakID.DuoLimitedResizingApp,
        Section.SPRINGBOARD,
        "Duo: Enlarge a Legacy App",
        FileLocation.springboardPreferencesHomeDomain,
        "SBBundleIdentifiersToForceSupportLimitedResizing",
        value="",
        kind=Kind.TEXT,
        bundle_identifier=True,
        min_version="27.1",
        supported_models=("iPhone19,4",),
        iphone_only=True,
        experimental=True,
        factory=_duo_limited_resizing,
        description="Requests limited resizing for one app without editing its IPA. Enter its bundle identifier. A side strip may remain.",
        warning="Verified only in the iOS 27.1 Duo simulator. Physical-device restore acceptance and effect are unverified. Replaces the limited-resizing app list with this one app; an empty value writes an empty list. Disabling leaves the device unchanged. Restore defaults removes the override, not any previous custom list. Does not apply the SDK stamp or Discord edge fix.",
    ),
    _t(
        TweakID.UIKitC2LowRefreshRateEnabled,
        Section.INTERNAL,
        "Allow Low-Refresh-Rate Animations",
        FileLocation.uikitInternalPreferencesHomeDomain,
        "C2LowRefreshRateEnabled",
        value=True,
        min_version="27.0",
        experimental=True,
        factory=lambda: _experimental_domain_boolean(
            FileLocation.uikitInternalPreferencesHomeDomain,
            "C2LowRefreshRateEnabled",
            True,
            False,
        ),
        description="Requests allowing eligible UIKit animations to use a lower refresh rate. Battery and performance effects are unknown.",
        warning="UIKitCore contains this preference reader on iOS 27.0, but the plist delivery path and override behavior are unverified. Applying it may change animation smoothness; battery savings are not established.",
    ),
    _t(
        TweakID.KeyboardImageCaching,
        Section.INTERNAL,
        "Keyboard Image Caching",
        FileLocation.keyboardSettingsHomeDomain,
        "KeyboardCachingDisabled",
        value=False,
        min_version="27.1",
        max_version="27.99",
        experimental=True,
        factory=_keyboard_image_caching,
        description="Enabled permits keyboard image caching; Disabled requests turning it off. Not Used leaves the preference untouched.",
        warning="Domain and Boolean consumer traced in iOS 27.1 Simulator 24A94425. The key also appears in retained iOS 27.2 firmware, but physical-device restore delivery and visible effects are unverified. Caching may already be enabled by default, so enabling this may change nothing. Disabling caching may worsen responsiveness. Restart affected apps or the device after an accepted write. An unreadable or missing backup baseline blocks applying; no empty baseline is substituted. Not Used does not undo an earlier write; Restore defaults removes the override rather than restoring a prior custom value.",
    ),
    *(
        _t(
            member,
            Section.INTERNAL,
            title,
            location,
            key,
            value=requested,
            min_version="27.0",
            max_version="27.99.99",
            experimental=True,
            factory=lambda location=location, key=key, requested=requested: (
                _system_setting(location, key, requested)
            ),
            description=description,
            warning="Preference reader and setter traced in Apple iOS 26.4 (23E254a) and iOS 27.0 (24A434) Simulator binaries. "
            "Uses a numeric 0/1 preference. Delivery is restricted to iOS 27 current-baseline merging; "
            "iOS 26 sparse writes could replace unrelated preferences and are not supported. "
            "Physical-device restore delivery and visible effects are not verified. Restart the device after applying. "
            "Not Used omits future writes; it does not undo an earlier apply. "
            "Missing or unreadable current preference baselines still block applying safely.",
        )
        for member, title, location, key, requested, description in (
            (
                TweakID.SystemReduceMotion,
                "System Settings: Reduce Motion",
                FileLocation.accessibilityPreferencesHomeDomain,
                "ReduceMotionEnabled",
                1,
                "Controls global Reduce Motion. Enabled requests On; Disabled requests Off.",
            ),
            (
                TweakID.SystemReduceTransparency,
                "System Settings: Reduce Transparency",
                FileLocation.accessibilityPreferencesHomeDomain,
                "EnhancedBackgroundContrastEnabled",
                1,
                "Controls global Reduce Transparency using the actual iOS EnhancedBackgroundContrastEnabled preference.",
            ),
            (
                TweakID.SystemAutoplayAnimatedImages,
                "System Settings: Stop Animated Image Autoplay",
                FileLocation.accessibilityPreferencesHomeDomain,
                "ReduceMotionAutoplayAnimatedImagesEnabled",
                0,
                "Enabled requests Auto-Play Animated Images Off. Disabled requests On.",
            ),
            (
                TweakID.SystemAutoplayMessageEffects,
                "System Settings: Stop Message Effect Autoplay",
                FileLocation.accessibilityPreferencesHomeDomain,
                "ReduceMotionAutoplayMessagesEffectsEnabled",
                0,
                "Enabled requests Auto-Play Message Effects Off. Disabled requests On.",
            ),
            (
                TweakID.SystemAttentionAware,
                "System Settings: Disable Attention Aware Features",
                FileLocation.accessibilityPreferencesHomeDomain,
                "AXSAttentionAwarenessFeatures",
                0,
                "Requests Attention Aware Features Off. This is not the separate Require Attention for Face ID setting.",
            ),
            (
                TweakID.SystemLiveSpeech,
                "System Settings: Disable Live Speech",
                FileLocation.accessibilityPreferencesHomeDomain,
                "LiveSpeechEnabled",
                0,
                "Requests Live Speech Off without deleting voices or changing Personal Voice sharing.",
            ),
            (
                TweakID.HomeScreenReduceMotion,
                "System Settings: Home Screen Motion Exception",
                FileLocation.springboardPreferencesHomeDomain,
                "ReduceMotionEnabled",
                0,
                "Enabled requests the SpringBoard/Home Screen per-app Reduce Motion override Off, without changing global Reduce Motion. "
                "Does not replace the Settings app list of registered per-app overrides.",
            ),
        )
    ),
    _t(
        TweakID.SystemRCSBusinessMessages,
        Section.INTERNAL,
        "System Settings: Disable RCS Business Messages",
        FileLocation.madridPreferencesHomeDomain,
        "RCSForBusinessEnabled",
        value=False,
        min_version="27.0",
        max_version="27.99.99",
        experimental=True,
        factory=lambda: _system_setting(
            FileLocation.madridPreferencesHomeDomain, "RCSForBusinessEnabled", False
        ),
        description="Enabled requests RCS business messages Off; Disabled requests On. Does not disable every Business Updates or Messages feature.",
        warning="MessagesSettingsUI BusinessSettingsHelper setter traced in iOS 26.4 (23E254a) and 27.0 (24A434): "
        "NSNumber numberWithBool -> CFPreferencesSetAppValue in com.apple.madrid, followed by synchronization and notification. "
        "Physical-device restore acceptance and effect are unverified. Restart after applying. "
        "Delivery is restricted to iOS 27 current-baseline merging; iOS 26 sparse writes are not supported. "
        "A readable current backup baseline is required. Not Used omits future writes and does not undo an earlier apply.",
    ),
    _t(
        TweakID.SystemSiriSharingSuggestions,
        Section.INTERNAL,
        "System Settings: Disable Siri Sharing Suggestions",
        FileLocation.sharingPreferencesHomeDomain,
        "SharingPeopleSuggestionsDisabled",
        value=True,
        min_version="27.0",
        max_version="27.99.99",
        experimental=True,
        factory=lambda: _system_setting(
            FileLocation.sharingPreferencesHomeDomain,
            "SharingPeopleSuggestionsDisabled",
            True,
        ),
        description="Enabled requests Siri suggestions when sharing Off. Disabled requests On. Does not disable search or Home Screen suggestions.",
        warning="iOS 27.0 (24A434) SiriSettings SuggestionsProvider setShowWhenSharingEnabled traced: "
        "NSUserDefaults suite com.apple.Sharing, setBool:forKey: SharingPeopleSuggestionsDisabled with the logical value inverted. "
        "iOS 26 writer not verified. Physical-device restore delivery and effect are unverified. "
        "Restart after applying. Current readable backup baseline required. Not Used does not undo an earlier apply.",
    ),
    _t(
        TweakID.SystemMessageSummarization,
        Section.INTERNAL,
        "System Settings: Disable Message Summarization",
        FileLocation.mobileSMSPreferencesHomeDomain,
        "messageSummarizationEnabled",
        value=False,
        min_version="27.0",
        max_version="27.99.99",
        experimental=True,
        requires_apple_intelligence=True,
        factory=lambda: _system_setting(
            FileLocation.mobileSMSPreferencesHomeDomain,
            "messageSummarizationEnabled",
            False,
        ),
        description="Requests Summarize Messages Off. Does not enable Apple Intelligence or change notification summaries.",
        warning="iOS 27.0 IMGenerativeModelsAvailabilityProvider setter traced through IMSetDomainValueForKey to "
        "CFPreferencesSetAppValue, using com.apple.MobileSMS and an NSNumber Boolean. Reader uses the same domain "
        "and key. This exact HomeDomain plist exists in an older iPhone16,2 / 27.0.1 (24A446) backup, but "
        "physical-device write acceptance and visible effect are unverified. A readable current baseline is "
        "required. Not Used omits future writes; it does not undo an earlier apply.",
    ),
    *tuple(
        _t(
            member,
            Section.INTERNAL,
            title,
            FileLocation.userActivityPreferencesHomeDomain,
            key,
            value=False,
            min_version="27.0",
            max_version="27.99.99",
            experimental=True,
            factory=HandoffPreferenceTweak,
            description="Writes the supplied Handoff preference candidate as a Boolean. Not a verified Settings replacement.",
            warning="User-supplied candidate; current iOS reader and writer are unverified. "
            "Requires a readable current preference baseline and iOS 27 merged delivery. "
            "The value may be ignored or overwritten. Not Used omits future writes, not an earlier override. "
            "May affect Continuity features; no battery savings have been measured.",
        )
        for member, title, key in (
            (
                TweakID.HandoffAdvertisingCandidate,
                "Disable Handoff",
                "ActivityAdvertisingAllowed",
            ),
        )
    ),
    *(
        _t(
            TweakID.SystemLockScreenMessaging,
            Section.INTERNAL,
            "System Settings: Disable Reply with Message While Locked",
            FileLocation.mobilePhonePreferencesHomeDomain,
            "LockScreenMessaging",
            value=False,
            min_version="27.0",
            max_version="27.99.99",
            experimental=True,
            factory=lambda: _system_setting(
                FileLocation.mobilePhonePreferencesHomeDomain,
                "LockScreenMessaging",
                False,
            ),
            description="Experimental request to disable replying with a message while locked.",
            warning="Key, Boolean type and domain come from an iOS 18.6 Settings declaration. "
            "iOS 26/27 reader, writer, restore acceptance and effect are unverified. "
            "Requires iOS 27 current-baseline merging. No authentication bypass. "
            "Not Used omits future writes; it does not undo an earlier override.",
        ),
    ),
    # --- iPhone Duo Model Spoof ---
    # Emulates iPhone Duo (iPhone19,4) foldable UI on regular iPhones.
    # Inspired by TrollPad (Misaka26) which spoofs iPhone → iPad; this
    # spoofs iPhone → iPhone Duo to get the foldable-display UI.
    _t(
        TweakID.DuoSpoofScreenType,
        Section.SPRINGBOARD,
        "Duo Spoof: Foldable Home Screen",
        FileLocation.springboard,
        "SBHomeScreenScreenTypeOverride",
        value=2,
        kind=Kind.NUMBER,
        min_value=0,
        max_value=3,
        step=1,
        reset_value=0,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.springboard, "SBHomeScreenScreenTypeOverride", 2, 0),
        description="Overrides the home screen type to the foldable layout used by iPhone Duo. "
        "Value 2 selects the Duo inner-display layout. Enter 0 to remove.",
        warning="Traced from iPhone Duo (iPhone19,4) SpringBoard on iOS 27.0. "
        "On a non-Duo iPhone the screen shape does not match, so icons and widgets may clip or overlap. "
        "Physical-device restore acceptance and visible effect are unverified. "
        "Restart after applying. Enter 0 and apply to remove the override.",
    ),
    _t(
        TweakID.DuoSpoofResizableApps,
        Section.SPRINGBOARD,
        "Duo Spoof: Resize All Apps",
        FileLocation.springboard,
        "SBForceAllPhoneAppsToBeResizableOnResizableDisplays",
        value=True,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.springboard,
            "SBForceAllPhoneAppsToBeResizableOnResizableDisplays", True, False),
        description="Forces all iPhone apps to support resizing, normally available only on "
        "iPad and iPhone Duo's foldable display.",
        warning="This is the same key as the iPad-only 'Resize iPhone Apps on Other Displays' "
        "tweak but applied to a regular iPhone. Apps may render incorrectly at non-native sizes. "
        "Restart after applying.",
    ),
    _t(
        TweakID.DuoSpoofMedusa,
        Section.SPRINGBOARD,
        "Duo Spoof: Multitasking",
        FileLocation.springboard,
        "SBForceMedusaAdoption",
        value=True,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.springboard, "SBForceMedusaAdoption", True, False),
        description="Forces iPad-style multitasking (Medusa) adoption. "
        "On iPhone Duo this enables the split-screen app pairs on the inner display.",
        warning="Medusa is iPadOS's internal multitasking system. Forcing it on a regular iPhone "
        "may cause layout issues or SpringBoard crashes. Restart after applying.",
    ),
    _t(
        TweakID.DuoSpoofWindowingUI,
        Section.SPRINGBOARD,
        "Duo Spoof: Windowing UI",
        FileLocation.springboard,
        "ChamoisWindowingUI",
        value=True,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.springboard, "ChamoisWindowingUI", True, False),
        description="Enables Stage Manager windowing UI elements. "
        "On iPhone Duo this provides window chrome for the foldable inner display.",
        warning="Chamois (Stage Manager) UI is designed for large displays. "
        "On a regular iPhone screen, windows may be unusable. Restart after applying.",
    ),
    _t(
        TweakID.DuoSpoofWindowDrag,
        Section.SPRINGBOARD,
        "Duo Spoof: Window Drag",
        FileLocation.springboard,
        "ChamoisWindowDragInteraction",
        value=True,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.springboard, "ChamoisWindowDragInteraction", True, False),
        description="Enables window drag interaction for moving app windows. "
        "Part of the Duo foldable display experience.",
        warning="Designed for touch interaction on iPhone Duo's larger inner display. "
        "On a regular iPhone, dragging gestures may conflict with normal navigation. "
        "Restart after applying.",
    ),
    # --- MobileGestalt Device Identity Overrides ---
    # Modify the MobileGestalt cache to change how iOS identifies the device.
    # These keys live inside CacheExtra in the MobileGestalt plist.
    _t(
        TweakID.MGSpoofProductType,
        Section.INTERNAL,
        "MobileGestalt: Product Type",
        FileLocation.mobileGestalt,
        "h9jDsbgj7xIVeIQ8S3/X3Q",
        value="iPhone19,4",
        kind=Kind.TEXT,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: MobileGestaltTweak("h9jDsbgj7xIVeIQ8S3/X3Q", "iPhone19,4"),
        description="Overrides the device's ProductType identifier in MobileGestalt. "
        "Default iPhone19,4 (iPhone Duo). Enter any valid Apple product identifier.",
        warning="Changing ProductType makes iOS report a different device model. "
        "This can break hardware-specific features, carrier settings, and OTA updates. "
        "Requires a full backup that includes the MobileGestalt cache. "
        "Restart after applying. Enter your real ProductType and apply to revert.",
    ),
    _t(
        TweakID.MGSpoofHardwareModel,
        Section.INTERNAL,
        "MobileGestalt: Hardware Model",
        FileLocation.mobileGestalt,
        "WOyMoMSV1FqFTMnfXQjVLw",
        value="V68AP",
        kind=Kind.TEXT,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: MobileGestaltTweak("WOyMoMSV1FqFTMnfXQjVLw", "V68AP"),
        description="Overrides the HardwareModel (board identifier) in MobileGestalt. "
        "Default V68AP (iPhone Duo). Enter any valid board ID.",
        warning="HardwareModel affects firmware selection and baseband pairing. "
        "An incorrect value may prevent OTA updates or cause boot loops after restore. "
        "Restart after applying.",
    ),
    _t(
        TweakID.MGSpoofArtworkDevice,
        Section.INTERNAL,
        "MobileGestalt: Device Description",
        FileLocation.mobileGestalt,
        "h8NtiPraTEmdd6iGRfSEBg",
        value="iPhone Duo",
        kind=Kind.TEXT,
        min_version="26.1",
        iphone_only=True,
        experimental=True,
        factory=lambda: MobileGestaltTweak("h8NtiPraTEmdd6iGRfSEBg", "iPhone Duo"),
        description="Overrides ArtworkDeviceProductDescription — the human-readable device name "
        "shown in Settings > General > About. Default 'iPhone Duo'.",
        warning="Cosmetic change only. Does not affect device behavior. "
        "Restart after applying.",
    ),
    _t(
        TweakID.MGSpoofDeviceClass,
        Section.INTERNAL,
        "MobileGestalt: Device Class",
        FileLocation.mobileGestalt,
        "LBJfwOEzExRxzlAnSuI7eg",
        value="iPhone",
        kind=Kind.TEXT,
        min_version="26.1",
        experimental=True,
        factory=lambda: MobileGestaltTweak("LBJfwOEzExRxzlAnSuI7eg", "iPhone"),
        description="Overrides DeviceClass (iPhone, iPad, iPod). "
        "Set to 'iPad' for TrollPad-style iPadOS UI on iPhone.",
        warning="Changing DeviceClass to iPad triggers iPadOS multitasking, dock, and layout "
        "which may not render correctly on an iPhone screen. Some apps may crash. "
        "Restart after applying.",
    ),
    # --- Display Resolution (IOMobileGraphicsFamily) ---
    _t(
        TweakID.ResolutionWidth,
        Section.INTERNAL,
        "Display Resolution: Width",
        FileLocation.resolution,
        "canvas_width",
        value=1179,
        kind=Kind.NUMBER,
        min_value=0,
        max_value=2000,
        step=1,
        reset_value=0,
        min_version="26.1",
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.resolution, "canvas_width", 1179, 0),
        description="Sets the display canvas width via IOMobileGraphicsFamily managed preference. "
        "Known values: iPhone 15/16=1179, iPhone 16 Pro=1206, iPhone 15/16 Pro Max=1290, "
        "iPhone 16 Pro Max=1320. Enable BOTH width and height together.",
        warning="DANGEROUS: A wrong resolution can bootloop the device, requiring DFU restore. "
        "Only use known width/height pairs. ManagedPreferences override takes priority over "
        "the system default. Set to 0 to remove. Restart after applying.",
    ),
    _t(
        TweakID.ResolutionHeight,
        Section.INTERNAL,
        "Display Resolution: Height",
        FileLocation.resolution,
        "canvas_height",
        value=2556,
        kind=Kind.NUMBER,
        min_value=0,
        max_value=4000,
        step=1,
        reset_value=0,
        min_version="26.1",
        experimental=True,
        factory=lambda: ExperimentalBooleanPlistTweak(
            FileLocation.resolution, "canvas_height", 2556, 0),
        description="Sets the display canvas height via IOMobileGraphicsFamily managed preference. "
        "Known values: iPhone 15/16=2556, iPhone 16 Pro=2622, iPhone 15/16 Pro Max=2796, "
        "iPhone 16 Pro Max=2868. Enable BOTH width and height together.",
        warning="DANGEROUS: A wrong resolution can bootloop the device, requiring DFU restore. "
        "Only use known width/height pairs. ManagedPreferences override takes priority over "
        "the system default. Set to 0 to remove. Restart after applying.",
    ),
)
