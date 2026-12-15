---
name: astra-animation
description: Create, revise, render or review cinematic 3D SaaS launch videos and product explainers with continuous camera movement, expressive mascots, music-driven motion, believable materials and detailed sound. Use for Astra-style motion graphics, Pragma launch-film revisions, companion handoffs, and matching narrated and song-only film deliveries.
---

# Astra Animation

Make the product action legible on mute. Give the audience one thing to follow as the camera moves and one emotional payoff when it lands. When asked for a finished film, deliver playable media and verify it.

## Choose the job

- **Continue a render.** Identify the last approved picture, audio, timeline, project and pending changes. Inspect running jobs and actual outputs. Preserve approved files. Resume missing sections where the source and render settings match. Keep timing, voice, credits and mixes unless the brief changes them.
- **Review or revise.** Find the exact cut. Watch with sound at speed, inspect suspect frames and listen again without the picture. Link each proposed change to a time, a visible or audible symptom and a way to check the result. Distinguish missing frames, duplicated poses, discontinuous camera velocity and playback overload. If only stills or silent tracks are accessible, say which evidence you used. Apply changes only when requested.
- **New film.** Establish the audience, product truth, one defining action and why it matters. Match the actual interface, assets, brand, licensing and requested duration. Resolve routine creative choices from the brief. Select or build a score and choose where the refrain, reveal and final hold land. Write a compact beat sheet with time, action, point of view, camera movement, sound and handoff to the next scene.

## Direct the film

For new animation or significant changes, use [Direction and sound](references/direction.md). Start with the hardest handoff and one close-up at delivery size. Evaluate silhouette, eye line, timing and readability before extending the setup.

1. Give the opening a cause and a reaction. Let a physical action awaken the product or character. Reveal the larger space through the same move.
2. Carry a recognizable object, gesture or line of travel into each transition. Preserve screen-space position, size, velocity, gaze and lens continuity across scene changes. Put the sharpest acceleration in the travel and let the audience read at the landing.
3. Give the main capability more screen time and a clearer outcome than supporting features. Show the state before, the action, who receives it and the new capability in use. Keep detail subtle and subordinate to the active face, text or control.
4. Sample camera, rigs, interface, pointer and effects from one absolute film clock. [Motion helpers](scripts/motion.mjs) supply frame-accurate beats, continuous 3D paths and a controlled arch with optional rebound. Use a shared rig and actual depth, contact, parallax and light response for hero shots.
5. Keep dialogue, lead vocal, instrumental, room tone and foley on separate stems when available. Time contacts to measured transients. Listen for word collisions, repeated stock hits and changes in voice. For variants, lock the picture and switch only the requested audio and caption tracks.

## Render and verify

Use [Render and delivery](references/delivery.md) for offline capture, exact reel joins, exporting and troubleshooting. Run [check_film.py](scripts/check_film.py) for constant-frame-rate masters. A timestamp check cannot establish smooth motion by itself. Inspect real decoded frames, listen through transitions, and test the delivered files in their intended player.

Keep the approved version and reproducible sources. Remove only expendable intermediates from the current job after verification, within the user's cleanup scope. Deliver clear links to the requested cuts and any review player. Report what changed, actual dimensions, duration, frame rate, tests and remaining limitations. Distinguish rendered 3D resolution from embedded raster assets.