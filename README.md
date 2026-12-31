# AfterNine

[Watch online](https://pankj2726.github.io/AfterNine-Android/) · [Download the signed Android APK](https://github.com/pankj2726/AfterNine-Android/releases/latest/download/release.apk)

AfterNine is a pilot for vertical motion comics. Three original two-part stories run 24 seconds per episode. Last Local is a railway mystery, Blue Hours follows a signal between windows, and Red Orbit is a time-loop story. English text carries the dialogue over synthesized ambient noise.

<img src="preview.png" width="280" alt="AfterNine home screen">

## Playback

Android 8+ with a current Android System WebView. The Android activity packages an HTML player and all six films. Use My list → Offline first to switch to streaming from the project's HTTPS origin. A media error triggers a local retry. The web version streams directly. No login, cross-device sync, analytics, payment processing or third-party catalog.

Explore sets a preferred genre. Home ranks series locally by unfinished episodes, next episodes, saved titles and genre, penalizing completed stories. This is deterministic ranking, with no external AI service. Clearing site or app storage clears history. Online playback sends ordinary web requests to GitHub Pages.

## Infrastructure

The public pilot uses static hosting from docs/ and progressive MP4. Run `node server.mjs` with Node 20+ for a standalone origin on port 8080 with byte-range seeking. For a new deployment use TLS, set originURL in docs/index.html to the HTTPS base ending in a slash and rebuild. The JSON catalog is also embedded in films.js for offline use. Refresh both together. New local episodes require a new APK. The player expects two episodes per series with consecutive IDs starting at zero.

## Build and verification

Use Linux with JDK 17 or 21, Android platform 35, Build Tools 35.0.0, and zip. Set BT to the Build Tools directory and JAR to the platform android.jar. Supply KS as the path to a private PKCS12 keystore and KSPASS via a secure environment. Run `bash build.sh`. The signed output is out/release.apk. ECJ may optionally point to the Eclipse compiler jar. Keep the same key for future releases and increment versionCode. The published build uses repository secrets AFTERNINE_KEYSTORE (base64) and AFTERNINE_PASSWORD for key continuity. Never print or commit them.

With Playwright Python installed, set CHROME to a Chrome executable with H.264 playback support and run `python test.py`. It exercises the unpacked APK player in Chrome. Physical Android installation and lifecycle tests remain pending.

## Content and funding

The six pilots were created for this project. No third-party shows were acquired or licensed. The rendering source is studio/films.py and requires Pillow, fontconfig, Playfair Display, Montserrat and FFmpeg. The artwork, dialogue and sound are generated for this pilot. No rights to third-party content are implied.

The pilot is free. The proposed business model is fixed-fee sponsorship per original season with a clearly marked sponsor card outside playback. A season breaks even when contracted fees cover production, rights, hosting, support and delivery. No sponsor, billing or revenue is in place. Before commercial release, move to a commercial media origin, confirm distribution rights by territory and term, and collect device QA results.
