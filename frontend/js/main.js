/**
 * Main Frontend Application Entry Point
 */

import { ApiClient } from './api.js';
import { Camera } from './camera.js';
import { MapRenderer } from './renderer.js';
import { InputHandler } from './events.js';
import { UIManager } from './ui.js';

class GameState {
  constructor() {
    this.points = 50;
    this.regionCount = 0;
    this.regions = [];
    this.neighbors = {};
    this.difficulty = {};
    this.regionIds = [];

    this.regionColors = {};
    this.selectedColor = 0;

    this.aiSteps = 0;
    this.solved = false;
    this.aiMode = false;
    this.currentHighlightRegion = null;
    this.hintRegion = null;

    this.aiTime = 0.0;
    this.humanTime = 0.0;
    this.humanStartTime = null;

    this._cachedCentroids = null;
  }

  setMapData(data) {
    this.regionCount = data.region_count;
    this.regions = data.regions;
    this.neighbors = data.neighbors;
    this.difficulty = data.difficulty;
    this.regionIds = data.region_ids;

    this._cachedCentroids = null;
    this.reset();
  }

  reset() {
    this.regionColors = {};
    this.aiSteps = 0;
    this.solved = false;
    this.currentHighlightRegion = null;
    this.hintRegion = null;
    this.aiTime = 0.0;
    this.humanTime = 0.0;
    this.humanStartTime = null;
  }

  getCentroids() {
    if (!this._cachedCentroids && this.regions) {
      this._cachedCentroids = this.regions.map((polygon) => {
        let sumX = 0, sumY = 0;
        polygon.forEach(([x, y]) => { sumX += x; sumY += y; });
        return { x: sumX / polygon.length, y: sumY / polygon.length };
      });
    }
    return this._cachedCentroids || [];
  }
}

class App {
  constructor() {
    this.canvas = document.getElementById('mapCanvas');
    this.gameState = new GameState();
    this.camera = new Camera();
    this.renderer = new MapRenderer(this.canvas, this.camera);
    this.ui = new UIManager();

    this.inputHandler = new InputHandler(
      this.canvas,
      this.camera,
      this.gameState,
      this.handleAction.bind(this)
    );

    window.appInstance = this;
    this.init();
  }

  async init() {
    this.renderer.resize();
    window.addEventListener('resize', () => {
      this.renderer.resize();
      this.render();
    });

    this.setupUIControls();
    await this.generateNewMap(50);
  }

  setupUIControls() {
    // Buttons in Play View
    document.getElementById('btnNewMap')?.addEventListener('click', () => this.generateNewMap(this.gameState.points));
    document.getElementById('btnReset')?.addEventListener('click', () => this.resetMap());
    document.getElementById('btnAiSolve')?.addEventListener('click', () => this.runAiSolve());
    document.getElementById('btnHint')?.addEventListener('click', () => this.getHint());
    document.getElementById('btnStartPlay')?.addEventListener('click', () => this.ui.switchView('play'));
    document.getElementById('btnWatchAi')?.addEventListener('click', () => {
      this.ui.switchView('play');
      this.runAiSolve();
    });

    // Difficulty Select dropdown
    const selectDifficulty = document.getElementById('selectDifficulty');
    if (selectDifficulty) {
      selectDifficulty.addEventListener('change', (e) => {
        const points = parseInt(e.target.value, 10);
        this.generateNewMap(points);
      });
    }

    // Color Palette Buttons
    document.querySelectorAll('.color-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const colorIdx = parseInt(btn.getAttribute('data-color'), 10);
        this.selectColor(colorIdx);
      });
    });
  }

  async generateNewMap(numPoints) {
    try {
      this.gameState.points = numPoints;
      const data = await ApiClient.generateMap(numPoints);
      this.gameState.setMapData(data);
      this.camera.reset();
      this.render();
      this.ui.updatePlayStats(this.gameState);
    } catch (err) {
      console.error('Failed to generate map:', err);
    }
  }

  resetMap() {
    this.gameState.reset();
    this.render();
    this.ui.updatePlayStats(this.gameState);
  }

  selectColor(colorIdx) {
    this.gameState.selectedColor = colorIdx;
    this.ui.updateSelectedColor(colorIdx);
  }

  async handleAction(action, payload) {
    if (action === 'render') {
      this.render();
    } else if (action === 'selectColor') {
      this.selectColor(payload);
    } else if (action === 'setDifficulty') {
      await this.generateNewMap(payload);
    } else if (action === 'reset') {
      this.resetMap();
    } else if (action === 'newMap') {
      await this.generateNewMap(this.gameState.points);
    } else if (action === 'setMode') {
      this.gameState.aiMode = (payload === 'ai');
      if (!this.gameState.aiMode && !this.gameState.humanStartTime) {
        this.gameState.humanStartTime = Date.now();
      }
      this.ui.updatePlayStats(this.gameState);
    } else if (action === 'aiSolve') {
      await this.runAiSolve();
    } else if (action === 'colorClick') {
      await this.handleCanvasClick(payload.x, payload.y);
    }
  }

  async handleCanvasClick(screenX, screenY) {
    const regionId = this.renderer.getRegionAt(screenX, screenY, this.gameState);
    if (regionId === null) return;

    // Start human timer if not started
    if (!this.gameState.humanStartTime && !this.gameState.solved) {
      this.gameState.humanStartTime = Date.now();
    }

    // Call REST API /validate endpoint
    try {
      const res = await ApiClient.validateMove(
        regionId,
        this.gameState.selectedColor,
        this.gameState.neighbors,
        this.gameState.regionColors
      );

      if (res.is_valid) {
        this.gameState.regionColors[regionId] = this.gameState.selectedColor;
        this.gameState.hintRegion = null;

        // Check if map is completely solved
        if (Object.keys(this.gameState.regionColors).length === this.gameState.regionCount) {
          this.gameState.solved = true;
          if (this.gameState.humanStartTime) {
            this.gameState.humanTime = (Date.now() - this.gameState.humanStartTime) / 1000.0;
          }
        }
        this.render();
        this.ui.updatePlayStats(this.gameState);
      }
    } catch (err) {
      console.error('Validation error:', err);
    }
  }

  async getHint() {
    try {
      const res = await ApiClient.getHint(
        this.gameState.regionCount,
        this.gameState.neighbors,
        this.gameState.regionColors
      );

      if (res.recommended_region !== null) {
        this.gameState.hintRegion = res.recommended_region;
        if (res.valid_colors && res.valid_colors.length > 0) {
          this.selectColor(res.valid_colors[0]);
        }
        this.render();
      }
    } catch (err) {
      console.error('Hint error:', err);
    }
  }

  async runAiSolve() {
    try {
      this.gameState.aiMode = true;
      this.gameState.reset();
      this.ui.updatePlayStats(this.gameState);

      const res = await ApiClient.solveMap(
        this.gameState.regionCount,
        this.gameState.neighbors,
        {}
      );

      if (res.solved) {
        // Animate the solution step-by-step
        const solution = res.solution;
        const regionEntries = Object.entries(solution);

        for (let i = 0; i < regionEntries.length; i++) {
          const [rIdStr, colorId] = regionEntries[i];
          const rId = parseInt(rIdStr, 10);

          this.gameState.regionColors[rId] = colorId;
          this.gameState.currentHighlightRegion = rId;
          this.gameState.aiSteps = i + 1;

          this.render();
          this.ui.updatePlayStats(this.gameState);

          await new Promise((resolve) => setTimeout(resolve, 30));
        }

        this.gameState.currentHighlightRegion = null;
        this.gameState.solved = true;
        this.gameState.aiTime = res.execution_time_seconds;
        this.render();
        this.ui.updatePlayStats(this.gameState);
      }
    } catch (err) {
      console.error('AI Solve error:', err);
    }
  }

  render() {
    this.renderer.render(this.gameState);
  }
}

// Bootstrap application when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
  new App();
});
