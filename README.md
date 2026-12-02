# pr-assets

Assets for the wezterm pull request that adds kitty Unicode placeholder
support (branch `kitty-unicode-placeholders`). Not code: this branch has no
history in common with wezterm.

- `index.html`: a stop-by-stop walkthrough of the change, served at
  https://liquidmasl.github.io/wezterm/
- `img/`: screenshots comparing kitty 0.32.2 with the branch
- `compare/`: the scripts behind them. Run them in kitty and in a build of
  the branch and compare:

  ```sh
  python3 compare/aspect.py
  python3 compare/sequence.py
  ```

  For tmux, `compare/tmux.conf` holds the two settings placeholders need:
  passthrough for the graphics escapes and true colour for the image id.
