---
name: big-file-phone-delivery
description: Get a large video or file onto an iPhone or Android phone so it saves instead of trying to stream or failing. It covers a forced-download link (Content-Disposition attachment), the Safari versus in-app browser trap, size and format choices, AirDrop and cable fallbacks, and a ready upload text file. Use whenever someone needs a big render on their phone or tablet for upload.
---

# Big file → phone delivery

You rendered a 2 GB video on a server or computer and need it on a phone or tablet to upload from YouTube Studio, TikTok or Instagram. Plain links either stream in the browser (no save option) or time out. This skill gets the file onto the device reliably.

## 1. Choose the file
- Deliver the version the platform needs, not the master. 1080p H.264/AAC MP4 with `-movflags +faststart` works everywhere.
- Long, mostly static videos (sleep loops, slideshows) can use a much lower bitrate: 2–4 Mbps at 1080p is plenty.
- Split the file only if the receiving app has a size limit. YouTube takes up to 256 GB; most phone uploads are fine up to a few GB.

## 2. Forced-download link (best)
Serve the file with a header that tells the browser to save it:
```
Content-Disposition: attachment; filename="my-video-20261209.mp4"
Content-Type: video/mp4
```
- **Caddy:**
  ```
  @mp4 path *.mp4
  header @mp4 Content-Disposition "attachment"
  file_server
  ```
- **Nginx:**
  ```
  location ~* \.mp4$ { add_header Content-Disposition "attachment"; }
  ```
- **Cloud storage:** set the object's `Content-Disposition` metadata (S3, R2 and GCS all support it), or use a signed URL with `response-content-disposition=attachment`.
- Use HTTPS. Plain HTTP downloads are blocked or warned about on modern phones.
- Use an unguessable path or a signed, expiring URL, and delete the file after delivery.

## 3. The in-app browser trap (iPhone)
Links opened inside Discord, Instagram, Gmail, Slack and similar apps use an in-app browser that **ignores the download header** and tries to play the video. Tell the user:
1. Long-press the link → **Open in Safari** (or copy it into Safari).
2. Safari shows "Do you want to download…?" → Download.
3. The file goes to **Files → Downloads**. Open it, tap Share → **Save Video** to put it in Photos, which most upload apps read from.

On Android, open the link in Chrome. The file lands in Downloads, and Google Photos or the upload app can pick it from there.

## 4. Fallbacks
- **Same Wi-Fi as a Mac:** AirDrop from Finder.
- **Cable:** Finder (iPhone) or file transfer (Android, USB "File transfer" mode).
- **Cloud drive apps** (Google Drive, Dropbox, iCloud Drive): upload, then use "Make available offline" or "Export → Save Video" in the app.
- **Tablet uploading to YouTube Studio:** the Studio app accepts files from the Files app on iPad and Android.

## 5. Ship an upload text file with it
Alongside the video, send a `.txt` with everything needed to fill in the upload form from the phone: title, description, tags, category, audience (made for kids: yes or no), visibility, schedule date and time with the zone, and thumbnail file name. Copying from a text file beats retyping on a phone.

## 6. Confirm
Ask for, or check, the file size on the device: it should match the source. Play the last 10 seconds, since truncated downloads usually fail at the end.
