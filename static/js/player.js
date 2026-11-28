/**
 * AutoAnnotate AI: High-Performance Canvas Stroke Player
 * Synchronizes vector handwriting with HTML5 Audio & Web Audio API
 */

document.addEventListener('DOMContentLoaded', () => {
  // DOM Elements
  const canvas = document.getElementById('whiteboard-canvas');
  const ctx = canvas.getContext('2d');
  const audio = document.getElementById('narration-audio');
  const btnPlayPause = document.getElementById('btn-play-pause');
  const playIcon = document.getElementById('play-icon');
  const pauseIcon = document.getElementById('pause-icon');
  const btnReset = document.getElementById('btn-reset');
  const timeScrubber = document.getElementById('time-scrubber');
  const currentTimeLabel = document.getElementById('current-time');
  const totalTimeLabel = document.getElementById('total-time');
  const playbackSpeed = document.getElementById('playback-speed');
  const activeStepDesc = document.getElementById('active-step-desc');
  const transcriptList = document.getElementById('transcript-list');
  const strokeGroupsList = document.getElementById('stroke-groups-list');

  // Tabs
  const tabBtns = document.querySelectorAll('.tab-btn');
  const tabPanes = document.querySelectorAll('.tab-pane');

  tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const target = btn.getAttribute('data-tab');
      tabBtns.forEach(b => b.classList.remove('active'));
      tabPanes.forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById(target).classList.add('active');
      if (target === 'interactive-player') {
        resizeCanvas();
        renderFrame();
      }
    });
  });

  // State
  let timeline = [];
  let transcript = null;
  let bgImage = new Image();
  let bgLoaded = false;
  let isPlaying = false;
  let animationFrameId = null;

  // Background Dimensions (2667x1500)
  const CANVAS_VIRTUAL_W = 2667;
  const CANVAS_VIRTUAL_H = 1500;

  // Load Background
  bgImage.src = '/media/background';
  bgImage.onload = () => {
    bgLoaded = true;
    resizeCanvas();
    renderFrame();
  };

  function resizeCanvas() {
    const rect = canvas.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(canvas.width / CANVAS_VIRTUAL_W, canvas.height / CANVAS_VIRTUAL_H);
  }

  window.addEventListener('resize', () => {
    resizeCanvas();
    renderFrame();
  });

  // Fetch Timeline & Transcript
  Promise.all([
    fetch('/api/timeline').then(r => r.json()),
    fetch('/api/transcript').then(r => r.json())
  ]).then(([tData, trData]) => {
    if (tData.success) {
      timeline = tData.timeline;
      populateStrokeGroups(timeline);
    }
    if (trData.success) {
      transcript = trData.transcript;
      populateTranscript(transcript);
    }
    renderFrame();
  }).catch(err => console.error("Error loading data:", err));

  // Populate Lists
  function populateTranscript(tr) {
    if (!transcriptList || !tr.segments) return;
    transcriptList.innerHTML = '';
    tr.segments.forEach(seg => {
      const item = document.createElement('div');
      item.className = 'timeline-item';
      item.innerHTML = `
        <div class="timeline-item-time">[${seg.start.toFixed(2)}s → ${seg.end.toFixed(2)}s]</div>
        <div class="timeline-item-text">${seg.text}</div>
      `;
      item.style.cursor = 'pointer';
      item.addEventListener('click', () => {
        audio.currentTime = seg.start;
        timeScrubber.value = seg.start;
        renderFrame();
      });
      transcriptList.appendChild(item);
    });
  }

  function populateStrokeGroups(tl) {
    if (!strokeGroupsList) return;
    strokeGroupsList.innerHTML = '';
    tl.forEach(g => {
      const item = document.createElement('div');
      item.className = 'timeline-item';
      item.innerHTML = `
        <div class="timeline-item-time">${g.start_time.toFixed(1)}s – ${g.end_time.toFixed(1)}s</div>
        <div class="timeline-item-text"><strong>${g.name}</strong> (${g.strokes.length} strokes)</div>
      `;
      item.style.cursor = 'pointer';
      item.addEventListener('click', () => {
        audio.currentTime = g.start_time;
        timeScrubber.value = g.start_time;
        renderFrame();
      });
      strokeGroupsList.appendChild(item);
    });
  }

  // Play / Pause controls
  btnPlayPause.addEventListener('click', togglePlay);
  function togglePlay() {
    if (audio.paused) {
      audio.play();
      isPlaying = true;
      playIcon.style.display = 'none';
      pauseIcon.style.display = 'block';
      loop();
    } else {
      audio.pause();
      isPlaying = false;
      playIcon.style.display = 'block';
      pauseIcon.style.display = 'none';
      cancelAnimationFrame(animationFrameId);
    }
  }

  btnReset.addEventListener('click', () => {
    audio.currentTime = 0;
    timeScrubber.value = 0;
    renderFrame();
  });

  playbackSpeed.addEventListener('change', (e) => {
    audio.playbackRate = parseFloat(e.target.value);
  });

  timeScrubber.addEventListener('input', (e) => {
    const val = parseFloat(e.target.value);
    audio.currentTime = val;
    renderFrame();
  });

  function formatTime(sec) {
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  }

  // Main Render Loop
  function loop() {
    if (!audio.paused) {
      timeScrubber.value = audio.currentTime;
      renderFrame();
      animationFrameId = requestAnimationFrame(loop);
    }
  }

  function renderFrame() {
    const curTime = audio.currentTime;
    currentTimeLabel.textContent = formatTime(curTime);

    if (!bgLoaded) return;

    // Reset transform & clear
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Apply scaling
    const scaleX = canvas.width / CANVAS_VIRTUAL_W;
    const scaleY = canvas.height / CANVAS_VIRTUAL_H;
    ctx.scale(scaleX, scaleY);

    // Draw background slide
    ctx.drawImage(bgImage, 0, 0, CANVAS_VIRTUAL_W, CANVAS_VIRTUAL_H);

    let activeStepName = "Listening / Waiting...";
    let activeTip = null;

    // Render strokes
    timeline.forEach(group => {
      if (curTime < group.start_time) return;

      if (curTime >= group.end_time) {
        // Fully rendered
        group.strokes.forEach(s => {
          drawPolyline(s.points, s.color, s.base_width);
        });
      } else {
        // In-progress
        activeStepName = group.name.replace(/_/g, ' ').toUpperCase();
        const dt = (curTime - group.start_time) / Math.max(0.01, group.end_time - group.start_time);
        const t_jerk = 10 * Math.pow(dt, 3) - 15 * Math.pow(dt, 4) + 6 * Math.pow(dt, 5);
        const targetLen = t_jerk * group.total_length;

        let accum = 0;
        group.strokes.forEach(s => {
          if (accum + s.total_length <= targetLen) {
            drawPolyline(s.points, s.color, s.base_width);
            if (s.points.length > 0) activeTip = s.points[s.points.length - 1];
          } else if (accum < targetLen) {
            const rem = targetLen - accum;
            const prog = rem / Math.max(1e-5, s.total_length);
            const { partial, tip } = getPartialStroke(s.points, prog);
            if (partial.length > 0) {
              drawPolyline(partial, s.color, s.base_width);
            }
            if (tip) activeTip = tip;
          }
          accum += s.total_length;
        });
      }
    });

    // Draw glowing stylus nib indicator
    if (activeTip) {
      drawStylusTip(activeTip[0], activeTip[1]);
    }

    activeStepDesc.textContent = activeStepName;
  }

  function drawPolyline(points, colorBGR, width) {
    if (!points || points.length < 2) return;
    ctx.beginPath();
    const r = colorBGR[2] !== undefined ? colorBGR[2] : colorBGR[0];
    const g = colorBGR[1];
    const b = colorBGR[0] !== undefined ? colorBGR[0] : colorBGR[2];
    ctx.strokeStyle = `rgb(${r}, ${g}, ${b})`;
    ctx.lineWidth = width;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    ctx.moveTo(points[0][0], points[0][1]);
    for (let i = 1; i < points.length; i++) {
      ctx.lineTo(points[i][0], points[i][1]);
    }
    ctx.stroke();
  }

  function getPartialStroke(points, progress) {
    if (!points || points.length === 0 || progress <= 0) return { partial: [], tip: null };
    if (progress >= 1.0) return { partial: points, tip: points[points.length - 1] };

    let total = 0;
    const lens = [0];
    for (let i = 1; i < points.length; i++) {
      total += Math.hypot(points[i][0] - points[i-1][0], points[i][1] - points[i-1][1]);
      lens.push(total);
    }

    const target = progress * total;
    let idx = 1;
    while (idx < lens.length && lens[idx] < target) {
      idx++;
    }

    if (idx >= points.length) return { partial: points, tip: points[points.length - 1] };

    const lPrev = lens[idx - 1];
    const lNext = lens[idx];
    const alpha = (target - lPrev) / Math.max(1e-5, lNext - lPrev);

    const p0 = points[idx - 1];
    const p1 = points[idx];
    const interX = p0[0] + alpha * (p1[0] - p0[0]);
    const interY = p0[1] + alpha * (p1[1] - p0[1]);

    const partial = points.slice(0, idx);
    partial.push([interX, interY]);
    return { partial, tip: [interX, interY] };
  }

  function drawStylusTip(x, y) {
    ctx.beginPath();
    ctx.arc(x, y, 12, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(88, 166, 255, 0.25)';
    ctx.fill();

    ctx.beginPath();
    ctx.arc(x, y, 7, 0, Math.PI * 2);
    ctx.strokeStyle = '#ff3b30';
    ctx.lineWidth = 2.5;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(x, y, 3, 0, Math.PI * 2);
    ctx.fillStyle = '#ffffff';
    ctx.fill();
  }

  // Programmatic hook for recording & external controls
  window.seekToTime = function(t) {
    audio.currentTime = t;
    timeScrubber.value = t;
    renderFrame();
  };
});
