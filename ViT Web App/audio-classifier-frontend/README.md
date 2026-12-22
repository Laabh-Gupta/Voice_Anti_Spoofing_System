# Archived Vision Transformer interface

This React client accompanies the [historical Vision Transformer backend](../audio_app/main.py). Review its checkpoint paths and original dependencies before launching it. The [current model and evaluation](../../README.md) use the compact CNN.

From this directory, run `npm ci` and `npm start`. Open [localhost:3000](http://localhost:3000). The client sends the selected recording as multipart field `file` to `http://127.0.0.1:8000/predict/`. The backend must already be running. Run `npm run build` for a static copy.

This older interface shows raw predictions. For uncertainty reporting and multi-window analysis use the [current web application](https://github.com/Laabh-Gupta/Voice-Anti-Spoofing-Web-App) or [Trace](https://anti-spoofing.netlify.app/).
