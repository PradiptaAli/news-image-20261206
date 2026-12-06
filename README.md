# Sum up 6 December's world news in one image

Entry for make.fun bounty `news-image-20261206`.

Sunday 6 December 2026, in one 1024x1024 PNG front page.

Lead story: the Fort Hood gunman executed by firing squad, the first
US military execution in 65 years. Also covered: the Fujian tunnel
blaze (26 killed), the Reko Diq mine attack in Pakistan (8 killed),
Houthi threats on Riyadh, Nvidia delaying its quarterly filing,
China's satellite missile-interception test, TSMC's fifth Arizona fab,
Bitcoin below $42,000, the MI6 chief on Russian losses in Ukraine,
Gaza bracing for another storm, and Trump's 300% tariff warning.

## How it works

`main.py` (Python 3.13, standard library only, no network) copies
the bundled `image.png` to `/output/entry.png`. Running it twice
produces the same bytes.

`image.png` was drawn with Pillow by the build script
`generate_image.py` (kept outside the submitted repo history in the
working folder, the image itself is the entry asset).

## License

MIT, see LICENSE.
