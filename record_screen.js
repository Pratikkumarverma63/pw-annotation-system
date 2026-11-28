/**
 * Tool Screen Recorder: Automated 30-Second Studio Demonstration Video
 * Captures real-time user interactions, live handwriting, tab switching,
 * and encodes a broadcast-quality MP4 video with FFmpeg.
 */

const { spawn } = require('child_process');
const path = require('path');
const puppeteer = require('puppeteer-core');

const DURATION_SEC = 30.0;
const FPS = 20;
const TOTAL_FRAMES = Math.round(DURATION_SEC * FPS); // 600 frames
const OUTPUT_PATH = path.join(__dirname, 'output', 'tool_process_recording_30s.mp4');

function easeInOutQuad(t) {
  return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

async function recordScreen() {
  console.log("=" .repeat(65));
  console.log(`  RECORDING 30-SECOND TOOL DEMO VIDEO (${TOTAL_FRAMES} frames @ ${FPS} fps)`);
  console.log(`  Output: ${OUTPUT_PATH}`);
  console.log("=" .repeat(65));

  const browser = await puppeteer.launch({
    executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    headless: "new",
    args: ["--no-sandbox", "--disable-gpu", "--window-size=1920,1080"]
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1920, height: 1080 });
  await page.goto("http://localhost:5050", { waitUntil: "networkidle0" });
  await new Promise(r => setTimeout(r, 1200)); // wait for canvas & assets

  // Inject realistic macOS virtual mouse pointer & click indicator
  await page.evaluate(() => {
    const cursor = document.createElement("div");
    cursor.id = "virtual-mouse";
    cursor.style.position = "fixed";
    cursor.style.top = "0";
    cursor.style.left = "0";
    cursor.style.width = "24px";
    cursor.style.height = "24px";
    cursor.style.zIndex = "9999999";
    cursor.style.pointerEvents = "none";
    cursor.style.transition = "transform 0.04s linear";
    cursor.innerHTML = `
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
        <path d="M5.5 3.5l11.5 11.5-4.5 1 3 5-2 1-3-5-3.5 3.5V3.5z" fill="#111111" stroke="#ffffff" stroke-width="1.8"/>
      </svg>
      <div id="click-ring" style="position:absolute; top:-6px; left:-6px; width:28px; height:28px; border-radius:50%; border:2px solid #58a6ff; opacity:0; transition: all 0.2s ease;"></div>
    `;
    document.body.appendChild(cursor);

    window.setVirtualMouse = (x, y, clicking = false) => {
      cursor.style.transform = `translate(${x}px, ${y}px)`;
      const ring = document.getElementById("click-ring");
      if (clicking) {
        ring.style.opacity = "1";
        ring.style.transform = "scale(1.4)";
      } else {
        ring.style.opacity = "0";
        ring.style.transform = "scale(0.8)";
      }
    };
  });

  // Spawn FFmpeg to stream JPEG frames into H.264 MP4
  const ffmpeg = spawn('/Users/pratikverma/bin/ffmpeg', [
    '-y',
    '-f', 'image2pipe',
    '-vcodec', 'mjpeg',
    '-r', String(FPS),
    '-i', '-',
    '-c:v', 'libx264',
    '-pix_fmt', 'yuv420p',
    '-preset', 'fast',
    '-crf', '18',
    OUTPUT_PATH
  ]);

  ffmpeg.stderr.on('data', () => {}); // silence pipe logs
  ffmpeg.on('error', (err) => console.error("FFmpeg process error:", err));

  let mousePos = { x: 960, y: 540 };

  console.log("Generating frames with real-time UI interactions...");
  const startTime = Date.now();

  for (let frameIdx = 0; frameIdx < TOTAL_FRAMES; frameIdx++) {
    const videoTime = frameIdx / FPS; // 0.0s to 30.0s
    let targetX = mousePos.x;
    let targetY = mousePos.y;
    let isClicking = false;

    // SCENARIO SCRIPT:
    // 1. 0.0s - 4.5s: Inspecting Metric Badges
    if (videoTime < 4.5) {
      if (videoTime < 1.2) {
        // Move towards Metric 1
        const progress = easeInOutQuad(videoTime / 1.2);
        targetX = lerp(960, 398, progress);
        targetY = lerp(540, 150, progress);
      } else if (videoTime < 2.4) {
        // Move to Metric 3
        const progress = easeInOutQuad((videoTime - 1.2) / 1.2);
        targetX = lerp(398, 960, progress);
        targetY = lerp(150, 150, progress);
      } else if (videoTime < 3.6) {
        // Move to Metric 4
        const progress = easeInOutQuad((videoTime - 2.4) / 1.2);
        targetX = lerp(960, 1240, progress);
        targetY = lerp(150, 150, progress);
      } else {
        // Move down towards play button
        const progress = easeInOutQuad((videoTime - 3.6) / 0.9);
        targetX = lerp(1240, 310, progress);
        targetY = lerp(150, 913, progress);
      }
    }
    // 2. 4.5s - 18.0s: Clicking Play & Scrubbing the Timeline
    else if (videoTime < 18.0) {
      if (videoTime < 5.2) {
        // Click play button
        targetX = 310;
        targetY = 913;
        isClicking = (videoTime >= 4.8 && videoTime <= 5.1);
        if (isClicking) {
          await page.evaluate(() => {
            const btn = document.getElementById("btn-play-pause");
            if (btn) btn.click();
          });
        }
      } else {
        // Drag along timeline scrubber (x: 411 to 1260 at y: 913)
        const scrubProgress = (videoTime - 5.2) / (18.0 - 5.2);
        targetX = lerp(411, 1260, scrubProgress);
        targetY = 913;
        isClicking = true; // dragging slider

        // Audio time from 0s to 68.5s
        const audioTime = scrubProgress * 68.5;
        await page.evaluate((t) => {
          if (window.seekToTime) window.seekToTime(t);
        }, audioTime);
      }
    }
    // 3. 18.0s - 24.0s: Switch to Tab 3 (Speech & Stroke Pipeline)
    else if (videoTime < 24.0) {
      if (videoTime < 19.0) {
        // Move to Tab 3
        const progress = easeInOutQuad((videoTime - 18.0) / 1.0);
        targetX = lerp(1260, 1017, progress);
        targetY = lerp(913, 227, progress);
        isClicking = (videoTime >= 18.8 && videoTime <= 19.0);
        if (isClicking) {
          await page.evaluate(() => {
            const tab3 = document.querySelector('button[data-tab="ai-pipeline"]');
            if (tab3) tab3.click();
          });
        }
      } else {
        // Hover and scroll through speech tokens
        const subTime = videoTime - 19.0;
        targetX = 1017 + Math.sin(subTime * 1.5) * 80;
        targetY = 400 + subTime * 25;
      }
    }
    // 4. 24.0s - 30.0s: Switch to Tab 2 (Video Player & Download Button)
    else {
      if (videoTime < 25.5) {
        // Move to Tab 2
        const progress = easeInOutQuad((videoTime - 24.0) / 1.5);
        targetX = lerp(mousePos.x, 689, progress);
        targetY = lerp(mousePos.y, 227, progress);
        isClicking = (videoTime >= 25.2 && videoTime <= 25.5);
        if (isClicking) {
          await page.evaluate(() => {
            const tab2 = document.querySelector('button[data-tab="video-player"]');
            if (tab2) tab2.click();
          });
        }
      } else if (videoTime < 28.0) {
        // Move up to the glowing download button
        const progress = easeInOutQuad((videoTime - 25.5) / 2.5);
        targetX = lerp(689, 1504, progress);
        targetY = lerp(227, 55, progress);
      } else {
        // Hover on download button
        targetX = 1504;
        targetY = 55;
        isClicking = (videoTime >= 28.5 && videoTime <= 29.0);
      }
    }

    mousePos = { x: targetX, y: targetY };
    await page.evaluate((x, y, clk) => {
      if (window.setVirtualMouse) window.setVirtualMouse(x, y, clk);
    }, targetX, targetY, isClicking);

    // Capture frame buffer
    const frameBuffer = await page.screenshot({ type: "jpeg", quality: 85 });
    ffmpeg.stdin.write(frameBuffer);

    if (frameIdx % 50 === 0 || frameIdx === TOTAL_FRAMES - 1) {
      const pct = ((frameIdx + 1) / TOTAL_FRAMES * 100).toFixed(1);
      const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
      const fpsReal = ((frameIdx + 1) / Math.max(0.1, (Date.now() - startTime) / 1000)).toFixed(1);
      console.log(`[Recording] ${pct}% | Frame ${frameIdx+1}/${TOTAL_FRAMES} | ${elapsed}s elapsed | Speed: ${fpsReal} fps`);
    }
  }

  ffmpeg.stdin.end();

  await new Promise((resolve) => {
    ffmpeg.on('close', resolve);
  });

  // Mux synchronized narration audio and subtle UI clicks
  console.log("Muxing audio narration and UI sound effects...");
  const tempMuxed = OUTPUT_PATH + '.muxed.mp4';
  const audioTrack = path.join(__dirname, 'output', 'tool_demo_audio_final.wav');
  const muxCmd = [
    '-y',
    '-i', OUTPUT_PATH,
    '-i', audioTrack,
    '-c:v', 'copy',
    '-c:a', 'aac',
    '-b:a', '192k',
    '-shortest',
    tempMuxed
  ];
  await new Promise((resolve, reject) => {
    const muxProcess = spawn('/Users/pratikverma/bin/ffmpeg', muxCmd);
    muxProcess.on('close', (code) => {
      if (code === 0) {
        require('fs').renameSync(tempMuxed, OUTPUT_PATH);
        resolve();
      } else {
        reject(new Error(`FFmpeg muxing failed with code ${code}`));
      }
    });
  });

  await browser.close();
  console.log("\n" + "=" .repeat(65));
  console.log("  30-SECOND TOOL DEMO RECORDING FINISHED!");
  console.log(`  Saved at: ${OUTPUT_PATH}`);
  console.log("=" .repeat(65));
}

recordScreen().catch(err => {
  console.error("Fatal recording error:", err);
  process.exit(1);
});
