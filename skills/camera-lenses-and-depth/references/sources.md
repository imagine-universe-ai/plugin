# Sources: camera-lenses-and-depth

All material is paraphrased; no text is copied. Wikipedia articles are CC BY-SA 4.0 (facts paraphrased); vendor documentation and blogs are used for ideas only.

- Wikipedia, Focal length — https://en.wikipedia.org/wiki/Focal_length — inverse relation of focal length and angle of view, equivalents, crop factor, normal lens ≈ 50 mm / ~53°.
- Wikipedia, Perspective distortion — https://en.wikipedia.org/wiki/Perspective_distortion — distortion depends on distance; compression.
- Wikipedia, Depth of field — https://en.wikipedia.org/wiki/Depth_of_field — the four factors of depth of field.
- Higgsfield, AI video camera control — https://higgsfield.ai/blog/ai-video-camera-control — one movement, speed and smoothness, start and finish, the dolly/zoom distinction, fixing aperture and light. A marketing blog.
- Runway, AI camera prompts — https://runway.com/resources/ai-camera-prompts — order of elements; chained verbs produce a "floating" drift; for a static shot, describe the motion in the scene and say the camera does not move.
- Amazon Nova, camera control — https://docs.aws.amazon.com/nova/latest/userguide/prompting-video-camera-control.md — movement vocabulary (pan, tilt, dolly, truck, pedestal, arc, aerial/FPV, whip, zoom, dolly zoom).
- LTX, prompting guide — https://docs.ltx.io/open-source-model/usage-guides/prompting-guide — describe movement relative to the subject and the end state of the frame; one light; no "chaos"; do not rely on lettering.
- Anamorphic lenses (StudioBinder, ASC "Practical Optics", DIYPhotography, RED, MasterClass) — 2× squeeze, divide the focal length by the squeeze for the horizontal angle, vertical bokeh, flares; per DIYPhotography the oval does not come from the aperture, and many "ana-fakes" exist. General references, summarized.

## Caveats
- Whether a named focal length actually changes geometry: in limited tests with Krea 2 the background compressed at 100–135 mm; there is no data for other models.
- Official camera command lists for Kling and MiniMax H3 were not available; third-party guides (bracketed commands, at most three chained, one main movement) are not confirmed by official documentation. The skill gives general rules.
