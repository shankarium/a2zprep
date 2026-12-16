# A2Z Prep Android app

A Trusted Web Activity that opens https://www.a2zprep.in/?source=app full screen in Chrome.
Pages, offline saving and progress all come from the website and its service worker, so most
updates reach the app without a new app release.

Every push to this branch builds an unsigned release bundle in GitHub Actions and saves it in
`output/`. It is signed afterwards with the upload key, which is kept outside this repository.

Package name: `in.a2zprep.app`. Raise `versionCode` in `app/build.gradle` for every new upload.
