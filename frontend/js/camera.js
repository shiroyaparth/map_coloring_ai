/**
 * 2D Viewport Camera Module for Canvas Pan and Zoom
 */

export class Camera {
  constructor(zoom = 1.0, offsetX = 0.0, offsetY = 0.0) {
    this.zoom = zoom;
    this.offsetX = offsetX;
    this.offsetY = offsetY;
    this.isDragging = false;
    this.lastMouseX = 0;
    this.lastMouseY = 0;

    this.ZOOM_MIN = 0.5;
    this.ZOOM_MAX = 3.0;
    this.ZOOM_STEP = 0.1;
  }

  /**
   * Convert world point to screen space
   */
  worldToScreen(x, y) {
    return {
      x: (x * this.zoom) + this.offsetX,
      y: (y * this.zoom) + this.offsetY,
    };
  }

  /**
   * Convert screen point to world space
   */
  screenToWorld(screenX, screenY) {
    return {
      x: (screenX - this.offsetX) / this.zoom,
      y: (screenY - this.offsetY) / this.zoom,
    };
  }

  /**
   * Transform array of world vertices to screen space
   */
  transformPolygon(polygon) {
    return polygon.map(([x, y]) => this.worldToScreen(x, y));
  }

  /**
   * Zoom centered at mouse cursor position
   */
  zoomAt(mouseScreenX, mouseScreenY, zoomDelta) {
    const oldZoom = this.zoom;
    let newZoom = this.zoom + zoomDelta;

    if (newZoom < this.ZOOM_MIN) newZoom = this.ZOOM_MIN;
    if (newZoom > this.ZOOM_MAX) newZoom = this.ZOOM_MAX;

    if (oldZoom > 0) {
      const scaleFactor = newZoom / oldZoom;
      this.offsetX = mouseScreenX - (mouseScreenX - this.offsetX) * scaleFactor;
      this.offsetY = mouseScreenY - (mouseScreenY - this.offsetY) * scaleFactor;
    }

    this.zoom = newZoom;
  }

  /**
   * Pan viewport
   */
  pan(dx, dy) {
    this.offsetX += dx;
    this.offsetY += dy;
  }

  /**
   * Reset camera to default initial state
   */
  reset() {
    this.zoom = 1.0;
    this.offsetX = 0.0;
    this.offsetY = 0.0;
    this.isDragging = false;
  }
}
