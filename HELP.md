# SwiftConnect — Setup and troubleshooting

[Back to downloads](README.md) · [Latest release](https://github.com/Lavender-05/SwiftConnect-Releases/releases/latest)

## Before connecting

- Use the matching Windows and Android versions from the latest published release.
- Windows 10/11 x64 and Android 10+ are supported.
- On Windows, complete **Set up microphone** if VB-CABLE is not already installed. Approve the official installer and restart if Windows requests it.
- Allow SwiftConnect to record audio on Android.

### Wi-Fi connection

1. Connect both devices to the same trusted private network.
2. Start the receiver on Windows. Allow the app on private Windows Firewall networks if prompted.
3. Select Wi-Fi on Android, tap **Find computers**, or manually enter the computer's displayed IPv4 address.
4. Enter the receiver's pairing PIN and tap **Connect**.
5. Select **CABLE Output (VB-Audio Virtual Cable)** as the recording input in your Windows application.

### USB connection

1. Connect the phone to the computer with a data-capable USB cable.
2. Enable **USB tethering** in Android settings.
3. Start the Windows receiver and select USB on Android.
4. Enter the PC's USB adapter IPv4 address and the same pairing PIN, then connect.

USB tethering is the wired network transport. A charging-only cable will not work.

## Connection problems

| Symptom | What to check |
| --- | --- |
| Computer not found | Confirm both devices are on the same network, the Windows receiver is running, and private-network firewall access is allowed. Enter the PC address manually if discovery is unavailable. |
| Connection permission denied (EACCES) | Check Android's per-app Wi-Fi/LAN access, any VPN or device firewall, network permissions, and the selected connection mode. |
| Connection times out | Verify the PC address, receiver status, pairing PIN, network isolation settings, and private firewall access. |
| USB cannot connect | Confirm USB tethering is enabled and use the PC's USB adapter address rather than its Wi-Fi address. |
| Disconnects when the screen locks | Check Android battery/foreground service restrictions and ensure microphone permission remains available. Behavior varies by device. |
| No microphone in Windows | Complete VB-CABLE setup, reboot if requested, and confirm CABLE Output is present in Windows sound input settings. |

The receiver uses TCP 47830 for audio transport and UDP 47831 for discovery. Do not expose these ports to the public internet.

## Audio problems

- **No audio:** Check phone and Windows mute states, selected recording device, gain, and push-to-talk settings.
- **Volume too quiet:** Raise microphone gain gradually. Reset returns manual gain to 0 dB. Optional AGC can keep voice level more consistent.
- **Distortion:** Lower gain if the captured signal clips. The limiter cannot repair audio that was already clipped by the phone.
- **Stereo unavailable:** Select Mono if the phone does not support stereo microphone capture.
- **Crackling or delay:** Try a stable private Wi-Fi connection or USB tethering, and use a supported sample rate. Connection statistics show network RTT and buffer behavior, not precise end-to-end audio latency.

## Updates

Starting with v2.4.3, releases use version-qualified EXE and APK names only. If you are using v2.4.2 or earlier and the new update is unavailable, manually download the latest release once. Close SwiftConnect on Windows before replacing the portable executable. On Android, install the new signed APK over the existing installation; do not uninstall it first. Future in-app updates use the version-qualified names. Windows updates replace the current executable in place, so its local filename may still show the version originally downloaded; the title bar shows the actual installed version.

Stop streaming before downloading or installing an update. Android may require confirmation and permission to install updates from SwiftConnect. Windows uses a portable EXE and needs a user-writable application folder.

If a check fails because the release service is unavailable, your installed application still works. Retry manually or wait for the next scheduled check.

For the first migration from an older differently identified Android app, install the signed SwiftConnect APK as a separate application and re-enter settings. Future SwiftConnect updates retain the same application ID and signing identity.

## Installation security warnings

SwiftConnect is distributed directly through this repository. Keep Microsoft Defender, SmartScreen and Google Play Protect enabled.

| Warning | What it means / what to do |
| --- | --- |
| Windows: "isn't commonly downloaded" or an unrecognized app | SwiftConnect's portable EXE may have low download reputation; its signed update manifest is not a trusted Windows publisher certificate. Verify the exact file and report the warning if concerned. |
| Android: unknown source or install confirmation | Android requires user consent to install apps outside Google Play. This is different from a harmful-app detection. |
| Android: "Install harmful app" / Play Protect block, or Windows malware detection | Stop installation. Do not override the warning or disable protection. Report the full warning, version, and SHA-256 so the developer can investigate and, if appropriate, appeal the classification. |

Only obtain files through [official releases](https://github.com/Lavender-05/SwiftConnect-Releases/releases). The existing in-app updater verifies signed metadata and package integrity. For a manual download, use PowerShell in the folder containing the file:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\SwiftConnect.exe
Get-FileHash -Algorithm SHA256 -LiteralPath .\SwiftConnect.apk
```

Run the command for the file you downloaded and compare the hash with the corresponding entry in that release's `update.json`. A matching hash or clean antivirus scan alone is not proof that a file is safe or approved by Google or Microsoft.

Developers can appeal incorrectly flagged APKs through [Google's app verification appeal](https://support.google.com/android/answer/2992033) and submit specific Windows malware detections to [Microsoft](https://www.microsoft.com/en-us/wdsi/filesubmission). Low download reputation by itself is not a malware verdict.

## Reporting a problem

[Open a public issue](https://github.com/Lavender-05/SwiftConnect-Releases/issues/new) with:

- SwiftConnect version on both devices.
- Windows and Android versions and phone model.
- Wi-Fi or USB connection type and a short description of the steps to reproduce.
- Exact error message, with any personal or sensitive information removed.

Do not include private signing keys, passwords, access tokens or pairing PINs.
