# Submission checklist

Two deliverables: **the repo** and **the reel**.

## 1. Record the voiceover

- Open `assets/wylth-reel-40s-no-voiceover.mp4` in CapCut.
- Record the **Voiceover** column of `projects/wylth-reel/script.md`, scene by scene,
  matching the in-out times. Don't do it in one take.
- Scenes 1-3 clipped and fast. Scene 4 onward, slow down and drop the pitch slightly.
- Leave the half-second before the snapback silent.
- Light background music under the VO, ducked. Export 1080x1920.

## 2. Push the repo

If it isn't already pushed:

```bash
cd second-brain
git init -b main
git add -A
git commit -m "Second brain: router, wikis, source ledger, seven skills"
gh repo create second-brain --public --source=. --push
```

## 3. Reply to Sheetal

Attach the dubbed reel and link the repo:

> Hi Sheetal - the reel is attached, and here's the second brain it came out of:
> github.com/pranavsinghpatil/second-brain
>
> The README walks through the structure, the Four C's mapping and the self-audit.
> The full shot-by-shot script, the claim ledger and the prompt log are in
> projects/wylth-reel/. Every claim in the reel traces to a source line in the repo;
> the one rhetorical figure is labelled illustrative in the script.
>
> Happy to walk through any of it.

## Before you send - check

- [ ] Repo is **public**
- [ ] Dubbed reel is 30-45s and the audio is clean
- [ ] `context/about-me.md` sounds like you - edit it, it's yours
- [ ] You can explain the Level 2 decision and the 14/20 audit score out loud
