# Sources: camera-lenses-and-depth

In our own words. Licenses: Wikipedia — CC BY-SA 4.0 (facts retold); vendor documents and blogs — ideas retold.

## External
- Wikipedia, Focal length — https://en.wikipedia.org/wiki/Focal_length — inverse relation of focal length and angle, equivalent, crop factor, normal ≈ 50 mm / ~53°. Verified.
- Wikipedia, Perspective distortion — https://en.wikipedia.org/wiki/Perspective_distortion — distortion is determined by distance, compression. Verified.
- Wikipedia, Depth of field — https://en.wikipedia.org/wiki/Depth_of_field — the four DoF factors (~90 % of the page read). Bokeh is not explained on the page.
- Search on anamorphic lenses (StudioBinder, ASC "Practical Optics 3", DIYPhotography, RED, MasterClass, etc.) — 2× squeeze, divide the focal length by the squeeze, vertical bokeh, flares; DIYPhotography: the oval does not come from the aperture, many "ana-fakes". The pages themselves were not opened; based on the search summary.
- Higgsfield, AI video camera control — https://higgsfield.ai/blog/ai-video-camera-control — one movement, speed and smoothness, start/finish, explicit dolly/zoom distinction, fix aperture and light. Verified; this is a marketing blog.
- Runway, AI camera prompts — https://runway.com/resources/ai-camera-prompts — order of elements; chained verbs produce a "floating" drift; static frame = describe the motion in the scene and say the camera does not move. Verified.
- Amazon Nova, camera control — https://docs.aws.amazon.com/nova/latest/userguide/prompting-video-camera-control.md — movement vocabulary (pan, tilt, dolly, truck, pedestal, arc, aerial/FPV, whip, zoom, dolly zoom). Verified.
- LTX docs, prompting guide — https://docs.ltx.io/open-source-model/usage-guides/prompting-guide — describe movement relative to the subject, the end state of the frame, one light, no "chaos", do not trust lettering. Verified.
- Hailuo/MiniMax: search — commands in square brackets, ≤3 chained, one main movement (third-party guides, minimax-ai.chat — not the official domain). NOT confirmed by official documentation; the H3 guide page (lumalabs) could not be retrieved (404).

## Studio guidelines
- Internal studio guidelines — not included in this package.

## Not confirmed
- That a named focal length actually changes geometry in Krea 2/GPT Image: confirmed only by the 14 November measurement (background compresses at 100–135 mm); no data for other models.
- Official camera command lists for Kling and MiniMax H3 were not obtained; the skill gives general rules.
- Kling guide: the official page was not read in full (search results only).


Figures checked against the Imagine Universe platform on 2026-12-05.
