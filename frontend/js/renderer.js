/**
 * HTML5 Canvas 2D Map Renderer Module
 */

const COLOR_MAP = {
  0: '#ef4444', // 0: Red
  1: '#10b981', // 1: Green
  2: '#3b82f6', // 2: Blue
  3: '#f59e0b', // 3: Yellow
};

export class MapRenderer {
  constructor(canvas, camera) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.camera = camera;
  }

  /**
   * Resize canvas to fill container
   */
  resize() {
    const rect = this.canvas.parentElement.getBoundingClientRect();
    this.canvas.width = rect.width;
    this.canvas.height = rect.height;
  }

  /**
   * Render complete frame
   */
  render(gameState) {
    if (!this.ctx) return;

    this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

    // 1. Draw Adjacency Connection Lines between Region Centroids
    this._drawConnections(gameState);

    // 2. Draw Region Polygons and Outlines
    this._drawRegions(gameState);
  }

  /**
   * Draw connection lines between neighboring centroids
   */
  _drawConnections(gameState) {
    if (!gameState.regions || !gameState.neighbors) return;

    this.ctx.strokeStyle = 'rgba(51, 65, 85, 0.4)';
    this.ctx.lineWidth = 1;

    const centroids = gameState.getCentroids();

    for (const [r1Str, adjList] of Object.entries(gameState.neighbors)) {
      const r1 = parseInt(r1Str, 10);
      if (!centroids[r1]) continue;

      const p1 = this.camera.worldToScreen(centroids[r1].x, centroids[r1].y);

      for (const r2 of adjList) {
        if (r1 < r2 && centroids[r2]) {
          const p2 = this.camera.worldToScreen(centroids[r2].x, centroids[r2].y);
          this.ctx.beginPath();
          this.ctx.moveTo(p1.x, p1.y);
          this.ctx.lineTo(p2.x, p2.y);
          this.ctx.stroke();
        }
      }
    }
  }

  /**
   * Draw filled region polygons, borders, and active highlights
   */
  _drawRegions(gameState) {
    if (!gameState.regions) return;

    gameState.regions.forEach((polygon, regionId) => {
      const screenPolygon = this.camera.transformPolygon(polygon);
      if (screenPolygon.length === 0) return;

      // Determine fill color
      let fillColor;
      if (regionId in gameState.regionColors) {
        fillColor = COLOR_MAP[gameState.regionColors[regionId]];
      } else {
        const degree = gameState.difficulty[regionId] || 0;
        let shade = 240 - (degree * 10);
        shade = Math.max(180, shade);
        fillColor = `rgb(${shade}, ${shade}, ${shade})`;
      }

      // Draw filled polygon
      this.ctx.fillStyle = fillColor;
      this.ctx.beginPath();
      this.ctx.moveTo(screenPolygon[0].x, screenPolygon[0].y);
      for (let i = 1; i < screenPolygon.length; i++) {
        this.ctx.lineTo(screenPolygon[i].x, screenPolygon[i].y);
      }
      this.ctx.closePath();
      this.ctx.fill();

      // Draw border
      this.ctx.strokeStyle = '#0f172a';
      this.ctx.lineWidth = 1;
      this.ctx.stroke();

      // Draw Active AI / Hint Highlight
      if (regionId === gameState.currentHighlightRegion) {
        this.ctx.strokeStyle = '#ec4899'; // Highlight pink
        this.ctx.lineWidth = 3;
        this.ctx.stroke();
      } else if (regionId === gameState.hintRegion) {
        this.ctx.strokeStyle = '#06b6d4'; // Cyan hint
        this.ctx.lineWidth = 3;
        this.ctx.stroke();
      }
    });
  }

  /**
   * Ray-casting algorithm to find region ID under screen coordinates
   */
  getRegionAt(screenX, screenY, gameState) {
    if (!gameState.regions) return null;

    for (let regionId = 0; regionId < gameState.regions.length; regionId++) {
      const polygon = gameState.regions[regionId];
      const screenPolygon = this.camera.transformPolygon(polygon);

      if (this.pointInPolygon(screenX, screenY, screenPolygon)) {
        return regionId;
      }
    }
    return null;
  }

  /**
   * Point-in-polygon ray-casting test
   */
  pointInPolygon(x, y, polygon) {
    let inside = false;
    for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
      const xi = polygon[i].x, yi = polygon[i].y;
      const xj = polygon[j].x, yj = polygon[j].y;

      const intersect = ((yi > y) !== (yj > y)) &&
        (x < (xj - xi) * (y - yi) / (yj - yi) + xi);
      if (intersect) inside = !inside;
    }
    return inside;
  }
}
