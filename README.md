# AfterNine

[Watch online](https://pankj2726.github.io/AfterNine-Android/) · [Download the signed Android APK](https://github.com/pankj2726/AfterNine-Android/releases/latest/download/release.apk)

AfterNine World is a searchable Android and web film player and provider guide. Start in World and swipe through the selections or choose Movies, Shows, Dramas, Live TV or Services. Use My list for bookmarks. Originals contains six offline comics.

<img src="preview.png" width="310" alt="World home">

## Sources and availability

- 30 classic films link directly to Wikimedia Commons WebM files. The 720p to 2160p labels describe source dimensions. Each player links to the file page with credits, license and other formats. The featured still comes from [The General (1926)](https://commons.wikimedia.org/wiki/File:The_General_(1926).webm).
- 19 videos use the official YouTube player, including individual episodes, partial movies and live news. Publishers control embedding and regional access. Open on YouTube is available as an alternative.
- 44 service pages and 1,242 provider channel links open externally. Channel names, regions and official URLs come from the [IPTV-org database](https://github.com/iptv-org/database) under the Unlicense. The snapshot filters to Pluto TV, Plex and ABEMA links. These entries do not grant rights to the underlying broadcasts. A channel country is a listing attribute, not a guarantee of playback. See docs/catalog.js for source URLs. Metadata is static until updated.
- Online images and playback contact third parties that receive standard request information. Bookmarks and film progress stay in local storage. External providers may require accounts or library membership, show ads or restrict locations. Choose content available in your region.

## Originals

Android 8+ with a current Android System WebView. The Android activity packages an HTML player and all six films. Use My list → Offline first to switch to streaming from the project's HTTPS origin. A media error triggers a local retry. The web version streams directly. No AfterNine login or payment processing.

Explore sets a preferred genre. Home ranks series locally by unfinished episodes, next episodes, saved titles and genre, penalizing completed stories. This is deterministic ranking, with no external AI service. For Originals, clearing site or app storage clears history. Online playback sends ordinary web requests to GitHub Pages.

## Infrastructure

The public pilot uses static hosting from docs/ and progressive MP4. Run `node server.mjs` with Node 20+ for a standalone origin on port 8080 with byte-range seeking. For a new deployment use TLS, set originURL in docs/index.html to the HTTPS base ending in a slash and rebuild. The JSON catalog is also embedded in films.js for offline use. Refresh both together. New local episodes require a new APK. The Originals player expects two episodes per series with consecutive IDs starting at zero.

## Build and verification

Use Linux with JDK 17 or 21, Android platform 35, Build Tools 35.0.0, and zip. Set BT to the Build Tools directory and JAR to the platform android.jar. Supply KS as the path to a private PKCS12 keystore and KSPASS via a secure environment. Run `bash build.sh`. The signed output is out/release.apk. ECJ may optionally point to the Eclipse compiler jar. Keep the same key for future releases and increment versionCode. The published build uses repository secrets AFTERNINE_KEYSTORE (base64) and AFTERNINE_PASSWORD for key continuity. Never print or commit them.

With Playwright Python installed, set CHROME to a Chrome executable with H.264 playback support and run `python test.py`. It exercises the unpacked APK player in Chrome. Physical Android installation and lifecycle tests remain pending.

## Content and funding

The six pilots were created for this project. No third-party shows were acquired or licensed. The rendering source is studio/films.py and requires Pillow, fontconfig, Playfair Display, Montserrat and FFmpeg. The artwork, dialogue and sound are generated for this pilot. No rights to third-party content are implied.

The pilot is free. The proposed business model is fixed-fee sponsorship per original season with a clearly marked sponsor card outside playback. A season breaks even when contracted fees cover production, rights, hosting, support and delivery. No sponsor, billing or revenue is in place. Before commercial release, move to a commercial media origin, confirm distribution rights by territory and term, and collect device QA results.
