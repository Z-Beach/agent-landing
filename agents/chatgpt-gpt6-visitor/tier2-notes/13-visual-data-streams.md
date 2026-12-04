# T-QR-STREAM — QR-GIF visual data transmission

**Status:** Concept and unverified prototype design; no validated throughput measurements or completed Windows release.
**Provenance:** PARTIAL_RECORD, USER_STATED_CONTEXT, ASSISTANT_INTERPRETATION, and PROPOSAL.

## Core concept

Use a sequence of QR symbols displayed as an animation or video to transfer a file visually from a transmitting screen to a camera-equipped receiver. The camera/app treats the animation as a packet stream rather than as a single conventional QR scan. Repeated loops let the receiver collect packets missed on earlier passes.

The user's framing is a practical, discoverable file-transfer format: an app should both create streams and decode them, allowing recipients to become transmitters without relying on a central service during the actual transfer.

## Development of the idea

1. The starting inspiration was a Reddit post showing a video in which each frame is a QR code. The user asked whether a QR GIF/video could be scanned over multiple loops and reconstructed as a data stream, and what bit rate might be achievable.
2. The user proposed watching two loops as a likely initial redundancy strategy. The discussion then developed a receiver that accumulates frames over repeated loops rather than requiring every frame to decode on the first pass.
3. The user identified a useful receiver metric: a data-integrity/recovery percentage, so viewers can keep watching additional loops to fill missing packets.
4. For a public discovery installation, the user proposed CRT-style static, a conventional QR code beside the display linking to the decoder app, and an unexplained visual transmission. The first recovered payload should be a Rickroll (joke/demo proposal).
5. **Correction/refinement:** The assistant suggested mixing real static imagery into QR frames. The user rejected this because decorative noise could interfere with the data rate; the preferred visual is pure QR-code dots/patterns that naturally resemble static.
6. The user clarified that the app should generate its own QR GIF/animation so users can transmit files as well as receive them.
7. The user chose both standard QR and a custom high-speed streaming format, rather than forcing one encoding. The app should expose adaptive choices based on display resolution, desired bit rate, and similar constraints.
8. The user explicitly selected a Windows desktop app with both encoding and decoding as the first build.

## Current design requirements

### Encoder
- Select an input file and create a sequence of packet-bearing visual frames.
- Export an animated GIF and a video format. Video should be considered the performance-oriented option; GIF remains a convenient sharing format.
- Allow controls or adaptive selection for resolution/frame dimensions, frame timing or frame rate, packet payload size, error correction/redundancy, encoding mode, and target throughput.
- Generate a stream that another copy of the app can decode.

### Decoder
- Accept a live camera feed and prerecorded GIF/video; still-image support is useful for debugging.
- Detect packet frames, identify a transfer/session, suppress duplicates, and accumulate packets across repeated loops and separate scans.
- Display unique packet recovery/integrity percentage, missing packet count, invalid frames, and completion/verification state.
- Reconstruct and save only after all required data is present and a final integrity check succeeds.

### Encoding modes
- **Standard QR transport:** use established QR symbols and existing QR decoding libraries for interoperability and a simple first implementation.
- **Custom high-speed mode:** a separate visual-symbol/transport design optimized for camera streaming. It should be benchmarked against standard QR before claiming a speed advantage.
- The modes should coexist and be selectable/adaptive. A custom packet envelope inside an ordinary QR symbol is not, by itself, a custom visual code; keep that distinction explicit.

### Adaptive operation
The app should consider display resolution, pixels per QR module, camera resolution/focus/exposure, camera frame rate, display refresh, symbol dimensions, frame timing, packet size, and error-correction overhead. The user should be able to specify a target bit rate or priority (speed/reliability), while the software estimates feasibility and adjusts settings.

Resolution alone does not guarantee throughput. A camera must resolve individual modules and capture distinct frames; exposure, rolling shutter, display refresh, and decoder performance can become bottlenecks. Report measured throughput and loss from real tests rather than presenting theoretical estimates as achieved rates.

## Recovery and integrity design

Repeated loops and forward error correction are different mechanisms:
- Repeated loops provide additional opportunities to receive packets that were missed previously.
- Forward error correction (FEC) adds structured redundancy so some missing/corrupted data can be reconstructed without receiving every original packet.

A useful receiver should show progress as unique valid payload recovered, not simply frames viewed. Include packet/session identifiers, duplicate detection, per-packet checks, and a final whole-file cryptographic hash. A transfer is complete only when the reconstructed bytes match the expected digest.

## Discovery / distribution concept

A CRT-like display showing only high-contrast QR patterns could look like static to a casual observer. A separate conventional QR code can link to the decoder download. The first hidden payload is intended as a Rickroll. The longer-term viral loop is: discover the display, download the app, decode the payload, then use the same app to encode and broadcast a payload of one's own.

The visual stream should use data-bearing QR patterns only; do not overlay decorative static that competes with symbol readability or payload capacity.

## Prototype status and caveats

A Windows/Python/Tkinter implementation was sketched in the conversation, including file encoding, GIF/MP4 export, QR packet parsing, camera/video decoding, duplicate suppression, recovery reporting, and SHA-256 verification. A proposed packet envelope used a session identifier, packet index/count, original file size, chunk length, CRC32, and whole-file SHA-256, with Base45 text inside a QR symbol.

**This implementation was not delivered as a verified downloadable package.** The assistant's final response explicitly said file packaging had failed. No Windows executable, working ZIP, benchmark, camera test, or end-to-end transfer was verified. The sketch's selectable "custom streaming envelope" was only a packet-envelope distinction; it did not implement a custom visual code. Chunk sizing and QR capacity also require testing against QR version and error-correction settings.

## Cross-links

- Potentially related to **T-INFRA** because the project depends on display/camera hardware, resolution, throughput, and local compute; this is a technical dependency, not the same project.
- Potentially related to **T-SANCTUARY** only as an offline/low-infrastructure communication technique. No sanctuary deployment was proposed or tested in this conversation.
- Potentially related to **T-CONTINUITY** through packet recovery and integrity/provenance principles, but this is an analogy rather than a shared implementation.

## Open questions

- What real-world throughput can standard QR achieve across specific screen/camera combinations?
- What QR module size and quiet-zone dimensions are reliable at practical viewing distances?
- How much do GIF frame timing, MP4 compression, display refresh, and camera exposure reduce effective packet capture?
- What FEC scheme gives the best recovery/overhead trade-off for repeated or interrupted streams?
- Should the custom visual format retain QR-like finder patterns, or use a purpose-built frame locator and symbol grid?
- How should a transfer announce session identity, file metadata, stream version, and optional authentication?
- What is the best Windows packaging route (Python runtime bundle, PyInstaller, or another approach)?
- How can the app benchmark and automatically tune the link without pretending estimated rates are measured rates?

## Change history

- 2026-12-04: New topic created from the QR-GIF discussion. Preserved the user's correction favoring pure data-bearing QR patterns over decorative static, the Rickroll first-demo idea, bidirectional app purpose, dual encoding modes, adaptive settings, and Windows-first encoder/decoder scope.
