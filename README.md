# Every hour, you

A small birthday gift that runs in the browser. The page code here is public.
The personal part (words and photos) is in `story.enc`, encrypted with
AES-256-GCM. It opens only with the key after the `#` in the link on the
printed card; the browser never sends that part of a link to the server.

Without the key, the page shows only a locked note.

## Changing the words or photos

Keep the private files on your own computer, in a `private/` folder
(never committed): `memories.js`, `1.jpg` to `4.jpg`, `music.m4a` and `key.txt`.

    node tools/encrypt.js private story.enc
    git add story.enc && git commit -m "Update story" && git push

Reusing the same `key.txt` keeps the printed card working.

## Music

The music is `private/music.m4a`, encrypted with the photos. To change it,
replace that file and run `tools/encrypt.js` again. It loops without a gap,
and its volume follows the scenes by itself.

## A new card

    pip install segno pillow
    python3 tools/make_qr.py private https://dineshgdk07.github.io/every-hour-you/
