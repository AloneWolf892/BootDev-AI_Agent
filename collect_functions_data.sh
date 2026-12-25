for f in functions/*.py config.py; do echo "### $f"; cat "$f"; echo; done | wl-copy
