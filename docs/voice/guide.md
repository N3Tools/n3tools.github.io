**N3** Voice — Offline dictation and meeting transcription for Windows

Windows 10 & 11 · x64 · MIT

Dictate into your apps or turn a meeting into a searchable transcript. Speech recognition runs on your PC.

[Download for Windows](https://github.com/DemonicPsychoII/PrivateFlow/releases/tag/v0.5.61)

## Find a moment in a meeting

Record with everyone’s permission or import a recording. Search the transcript, jump to a timestamp and export text, subtitles or Markdown.

## Dictate into any app

Press Ctrl + Alt + Space, speak and press it again. The text appears where you started. Dictate in English, German or Spanish. You don’t need a graphics card.

## What stays on my PC?

Audio stays on your computer. You can also keep text local. If you choose a remote service, Concise can send the transcript and vocabulary. API meeting notes can send the transcript and template instructions.

## Install

You need Windows 10 or 11 on x64 and about 0.4 GB of disk space, or about 6 GB with an NVIDIA graphics card, which gets larger and faster models.

1. Download `PrivateFlow-win-x64.zip` from the [release page](https://github.com/DemonicPsychoII/PrivateFlow/releases/tag/v0.5.61).
2. Optional but recommended: in PowerShell, run `Get-FileHash .\PrivateFlow-win-x64.zip` and compare the result with `SHA256SUMS` on the release page. To confirm that this list is genuine, [check its signature](https://github.com/DemonicPsychoII/PrivateFlow/tree/v0.5.61#code-signing-policy) too.
3. Extract the ZIP and open the folder.
4. Double-click **Install Private Flow.cmd**. Setup downloads the speech models and checks them.
5. Close the welcome message with **OK**. To test speech recognition with a generated voice, open **Settings → Speech recognition** and choose **Run check**.

> N3 Voice was called Private Flow. This release still uses the old name for the download, the installer and the Start menu entry. The interface is in English.

## Dictate your first text

1. Click into the text field where you want the words, in any app.
2. Press **Ctrl + Alt + Space** and speak.
3. Press **Ctrl + Alt + Space** again. The text appears where you started.

Press **Esc** to discard a recording. If you switch to another window before the text is ready, it isn’t pasted. A message tells you where to find it. If it says the text is on the clipboard, press **Ctrl + V**. Otherwise open **Dictate** and choose **Copy** first.

Prefer to hold the keys while you speak? Choose **Hold to talk** under **Settings → Shortcuts**.

## Choose how the text reads

| Text style | What it does | Where the text goes |
| --- | --- | --- |
| Exact | Keeps the recognized words | Stays on your PC |
| Clean | Removes filler words and applies corrections such as “Tuesday, no wait, Wednesday” | Stays on your PC |
| Local polish | Rewrites with a language model on your PC, an extra download of about 2.5 GB | Stays on your PC |
| Concise | Rewrites with the online service you set up | Text and vocabulary go to that service |

Change the style under the text on **Dictate** or in **Settings → Text style**.

## Teach it names and terms

- **Names and terms** tell speech recognition which spelling you prefer. Add them under **Vocabulary**.
- **Corrections** replace a phrase it keeps getting wrong.
- **Snippets** insert a longer text when you say a short phrase.
- **Add a term pack** adds ready-made terms for embedded systems, medical devices or software development.

## Record a meeting

> Get everyone’s permission before you record.

1. Open **Meetings** and check the microphone, system audio and languages below the transcript.
2. Choose **Start meeting**. The text you see while recording is a preview.
3. Choose **Stop and finish**. N3 Voice transcribes the whole recording again, more accurately.
4. Open **History** to search the transcript, play a passage from its timestamp or export text, subtitles or Markdown.

Already have a recording? Choose **Import recording** for WAV, MP3, M4A, MP4, WMA, FLAC or AAC. The original file stays unchanged.

## Shortcuts

| Action | Default |
| --- | --- |
| Start and stop dictation | **Ctrl + Alt + Space** |
| Discard a dictation | **Esc** |
| Search pages and settings | **/** |
| Meeting, mark a moment, voice memo, switch text and WAV | Not set. Choose them under **Settings → Shortcuts**. |

## What leaves your PC

N3 Voice never sends audio. Text can leave your PC if you turn on one of these:

An online service, for Concise or API meeting notes. The badge at the top of the window then shows **API in use**.

A notes folder, under **Settings → Meeting defaults → Write notes to a folder**. N3 Voice saves the notes of each meeting there. The badge shows **Network notes** for a network folder and **Notes folder** for a folder on your PC. A cloud program that syncs a folder on your PC can upload the notes.

If you use both, the badge shows only **API in use**. With neither, it shows **On this PC**. N3 Voice also contacts the internet to download models and check for updates.

## Fix a problem

| What you see | What helps |
| --- | --- |
| Nothing is pasted | Release **Ctrl** and **Alt** and stay in the same window. If the message says the text is on the clipboard, press **Ctrl + V**. Otherwise choose **Copy** on **Dictate** first, because the clipboard can still hold something else. Password fields that Windows recognizes are skipped. Some apps don’t mark theirs, so don’t dictate while one is selected. |
| No sound from the microphone | Choose your microphone under **Settings → Microphone and speakers** and check that it isn’t muted. |
| Setup says the Visual C++ runtime is missing | Install it [from Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe), then run setup again. |
| Windows blocks the app | The app has no Windows publisher signature yet, so Smart App Control can block it. Windows records the blocked file in Event Viewer under **CodeIntegrity**. |
| Wrong language | Choose your language instead of **Automatic** when you dictate in only one. |

## Update or uninstall

N3 Voice offers new versions itself. You can also check under **Settings → About and updates**.

Uninstalling permanently deletes your meetings, voice memos, WAV recordings and saved test clips, along with anything else in `%LOCALAPPDATA%\PrivateFlow`. First export the meetings and copy the memos and files you want to keep. The test clips are in `%USERPROFILE%\PrivateFlowEvaluation\dictation-clips`.

Then run this in PowerShell. It lists what it will delete and asks first.

`powershell -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Programs\PrivateFlow\scripts\uninstall.ps1"`

Looking for one specific setting? The [full reference](https://github.com/DemonicPsychoII/PrivateFlow/blob/v0.5.61/docs/GUIDE.md) covers them all.
