# SwiftConnect

<img src="assets/logo.png" alt="SwiftConnect logo" width="112" height="112">

**Turn your Android phone into a microphone for your Windows PC.**

Connect over Wi-Fi or USB tethering, then select the system-wide microphone in your preferred calls, games or recording applications. SwiftConnect works over a local connection without an account or internet service for audio streaming.

## Download

<!-- swiftconnect-downloads:start -->
| **Windows** | **Android** |
| :---: | :---: |
| Windows 10 or 11 · x64 | Android 10 or newer |
| **[Download SwiftConnect-v2.4.10.exe](https://github.com/Lavender-05/SwiftConnect-Releases/releases/latest/download/SwiftConnect-v2.4.10.exe)** | **[Download SwiftConnect-v2.4.10.apk](https://github.com/Lavender-05/SwiftConnect-Releases/releases/latest/download/SwiftConnect-v2.4.10.apk)** |
<!-- swiftconnect-downloads:end -->

[Latest release and release notes](https://github.com/Lavender-05/SwiftConnect-Releases/releases/latest) · [All releases](https://github.com/Lavender-05/SwiftConnect-Releases/releases) · [Setup and troubleshooting](HELP.md)

The links are refreshed automatically after each published release. If a link is temporarily unavailable, use the latest release page above. Starting in v2.4.3, each downloadable filename contains its version; install or run only the file for your device.

## Quick setup

1. **Windows:** Run the EXE and choose **Set up microphone** if prompted. Approve the bundled VB-CABLE driver setup; restart Windows if required.
2. **Android:** Install the signed APK and allow microphone access.
3. **Connect:** Start the Windows receiver. In the Android app, choose Wi-Fi or USB, find the computer or enter its IP address, and enter the pairing PIN.
4. **Use the microphone:** Select **CABLE Output (VB-Audio Virtual Cable)** in Windows, Discord, Google Meet, Zoom, OBS, Steam, Valorant or another application that supports a Windows recording device.

<table>
<tr><th>Wi-Fi</th><th>USB</th></tr>
<tr><td>Connect the phone and computer to the same trusted private network. The PC may be connected by Ethernet to the same router.</td><td>Connect using a data-capable cable, then enable Android USB tethering and choose USB in SwiftConnect.</td></tr>
</table>

[Need help connecting?](HELP.md#connection-problems)

## Features

| Audio | Connection and convenience |
| --- | --- |
| Mono or stereo, selectable sample rates | Wi-Fi and USB tethering |
| Microphone mute, gain control and boost | Local device discovery and reconnection |
| Live audio meters, optional AGC and peak limiter | Background audio streaming |
| Configurable Windows push-to-talk and shortcuts | Light, dark and system themes |
| Optional noise processing and device-dependent effects | Built-in updater for both platforms |

Stereo and some audio effects depend on the phone hardware. Background streaming and screen-lock behavior depend on Android's operating-system and battery restrictions.

## Updating SwiftConnect

**One-time upgrade starting with v2.4.3:** Versions through v2.4.2 require a manual download once because the release filenames are changing. Close the Windows receiver and replace its EXE; on Android, install the signed APK over the existing app without uninstalling. Future updates use the new versioned names.

The application checks for updates at startup and every 60 minutes while open (Android: foreground only). When an update is available, you choose whether to download and install it. Active microphone streaming must be stopped before installation.

<details>
<summary><strong>Which files do I need to download?</strong></summary>

For a normal installation, download the Windows EXE or Android APK above. The updater automatically uses `update.json` and `update.sig` to verify updates; do not download those files manually.

Third-party notices describe bundled software. GitHub's **Source code (zip)** and **Source code (tar.gz)** archives are snapshots of this public distribution repository, not the application installers or private source.

</details>

<details>
<summary><strong>Moving from an older Android app?</strong></summary>

SwiftConnect uses the permanent Android application ID `com.swiftconnect.app`. Install the new signed APK once, configure your phone settings, and remove the older app when you no longer need it. The two apps are separate Android installations.

</details>

## Privacy and security

- Audio is relayed directly over the local connection; SwiftConnect does not upload recordings to a cloud service.
- Audio is unencrypted by default. Optional encrypted streaming is available from v2.4.3: enable encryption on both devices and enter the temporary key shown on Windows. Use a trusted local network or USB tethering and do not expose the receiver ports publicly.
- Release updates are signed and verified before installation. The installed microphone continues to work if the update service is unavailable.

## Support

[Setup and troubleshooting](HELP.md) · [Report an issue or request a feature](https://github.com/Lavender-05/SwiftConnect-Releases/issues/new)

When reporting problems, include your app version, Android/Windows versions, connection type and the exact error message. Do not post pairing PINs, private keys, access tokens or other sensitive information.

SwiftConnect uses the original standard VB-CABLE driver from [VB-Audio Software](https://vb-cable.com/). See the third-party notices included in each release. This repository distributes official packages; the application source and signing credentials are not included.
