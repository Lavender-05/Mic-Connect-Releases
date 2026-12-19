# SwiftConnect

Use your Android phone as a microphone on Windows over the same Wi-Fi network or a wired USB-tethering connection.

## Download latest version

| Windows | Android |
| :---: | :---: |
| **[⬇ Download SwiftConnect.exe](https://github.com/Lavender-05/SwiftConnect-Releases/releases/latest/download/SwiftConnect.exe)** | **[⬇ Download SwiftConnect.apk](https://github.com/Lavender-05/SwiftConnect-Releases/releases/latest/download/SwiftConnect.apk)** |
| Windows 10/11 (64-bit) | Android 10 or newer |

Both links always download the latest published stable release.

[View release notes and all versions](https://github.com/Lavender-05/SwiftConnect-Releases/releases).

## Getting started

1. Run the Windows application. If needed, choose **Set up microphone** and approve the bundled VB-CABLE driver installation.
2. Install the signed Android APK on your phone.
3. Start the Windows receiver and connect from your phone using Wi-Fi or USB tethering.
4. Select **CABLE Output (VB-Audio Virtual Cable)** as the microphone in your preferred Windows application.

## Application updates

SwiftConnect checks for new releases on startup and every 60 minutes while open (Android: foreground only). Updates are downloaded and installed only with your approval.

A release includes signed update metadata (`update.json` and `update.sig`) and third-party notices. You do not need to download those files manually. GitHub's automatically generated source archives are not installers.

Only approved, published releases are offered to the updater. If the release service is temporarily unavailable, microphone streaming continues to work normally. The next scheduled check retries.

**Migrating from an older Android version?** SwiftConnect uses the new permanent application ID `com.swiftconnect.app`. Install the signed SwiftConnect APK once, then configure your phone's settings again. Your older app is separate and can be removed when you are ready.

This repository distributes official release packages. Application source code and signing credentials are not included.
