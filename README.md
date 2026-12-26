# Spoloh support

Support page and privacy policy of [Spoloh](https://rkhakov.github.io/spoloh-support/), a tower defense game for iPhone, iPad and Mac. The site speaks the nine languages of the game.

To ask a question or report a bug, write to support@khakov.com.

## Changing the site

The texts are in `texts.py`, the look is in `style.css`. After a change run `./build.py`, which writes the pages, and commit them too. `./test.py` checks that every language has every text and that no link is broken. GitHub Actions runs both for every pull request and fails if the committed pages are out of date. GitHub Pages publishes every push to `main`.

The game opens `index.html` and `privacy.html` in the folder of its language, English at the root. The App Store has the same addresses. Keep the names of the files and folders.

The pictures in `art` come from the renderer of the game.
