/**
 * Event Listener & Input Handler Module
 */

export class InputHandler {
  constructor(canvas, camera, gameState, onAction) {
    this.canvas = canvas;
    this.camera = camera;
    this.gameState = gameState;
    this.onAction = onAction;

    this._bindMouseEvents();
    this._bindKeyboardEvents();
  }

  _bindMouseEvents() {
    // 1. Mouse Wheel Zoom
    this.canvas.addEventListener('wheel', (e) => {
      e.preventDefault();
      const rect = this.canvas.getBoundingClientRect();
      const mouseX = e.clientX - rect.left;
      const mouseY = e.clientY - rect.top;

      const zoomDelta = e.deltaY < 0 ? 0.15 : -0.15;
      this.camera.zoomAt(mouseX, mouseY, zoomDelta);
      this.onAction('render');
    });

    // 2. Mouse Down (Start Drag / Click)
    this.canvas.addEventListener('mousedown', (e) => {
      const rect = this.canvas.getBoundingClientRect();
      const mouseX = e.clientX - rect.left;
      const mouseY = e.clientY - rect.top;

      if (e.button === 2 || e.button === 1) { // Right or Middle click for Pan
        this.camera.isDragging = true;
        this.camera.lastMouseX = e.clientX;
        this.camera.lastMouseY = e.clientY;
      } else if (e.button === 0 && !this.gameState.aiMode) { // Left click for coloring
        this.onAction('colorClick', { x: mouseX, y: mouseY });
      }
    });

    // 3. Mouse Move (Pan Viewport)
    window.addEventListener('mousemove', (e) => {
      if (this.camera.isDragging) {
        const dx = e.clientX - this.camera.lastMouseX;
        const dy = e.clientY - this.camera.lastMouseY;
        this.camera.lastMouseX = e.clientX;
        this.camera.lastMouseY = e.clientY;

        this.camera.pan(dx, dy);
        this.onAction('render');
      }
    });

    // 4. Mouse Up
    window.addEventListener('mouseup', (e) => {
      if (e.button === 2 || e.button === 1) {
        this.camera.isDragging = false;
      }
    });

    // Disable context menu on right click
    this.canvas.addEventListener('contextmenu', (e) => e.preventDefault());
  }

  _bindKeyboardEvents() {
    window.addEventListener('keydown', (e) => {
      if (['1', '2', '3', '4'].includes(e.key)) {
        const colorIndex = parseInt(e.key, 10) - 1;
        this.onAction('selectColor', colorIndex);
      } else if (e.key === '5') {
        this.onAction('setDifficulty', 20);
      } else if (e.key === '6') {
        this.onAction('setDifficulty', 50);
      } else if (e.key === '7') {
        this.onAction('setDifficulty', 80);
      } else if (e.key.toLowerCase() === 'r') {
        this.onAction('reset');
      } else if (e.key.toLowerCase() === 'n') {
        this.onAction('newMap');
      } else if (e.key.toLowerCase() === 'h') {
        this.onAction('setMode', 'human');
      } else if (e.key.toLowerCase() === 'a') {
        this.onAction('setMode', 'ai');
      } else if (e.code === 'Space') {
        e.preventDefault();
        this.onAction('aiSolve');
      }
    });
  }
}
