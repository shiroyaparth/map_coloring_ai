/**
 * FastAPI REST API Client Module
 */

const API_BASE_URL = 'http://127.0.0.1:8000';

export class ApiClient {
  /**
   * Check backend health status
   */
  static async getHealth() {
    const response = await fetch(`${API_BASE_URL}/health`);
    return await response.json();
  }

  /**
   * Generate Voronoi map data from backend
   * @param {number} numPoints Number of seed points (default: 50)
   */
  static async generateMap(numPoints = 50) {
    const response = await fetch(`${API_BASE_URL}/generate-map`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ num_points: numPoints }),
    });

    if (!response.ok) {
      throw new Error(`Map generation failed: ${response.statusText}`);
    }

    return await response.json();
  }

  /**
   * Solve map using backend MRV + Backtracking search
   * @param {number} numRegions 
   * @param {Object} neighbors 
   * @param {Object} currentColors 
   */
  static async solveMap(numRegions, neighbors, currentColors = {}) {
    const response = await fetch(`${API_BASE_URL}/solve`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        num_regions: numRegions,
        neighbors: neighbors,
        current_colors: currentColors,
      }),
    });

    if (!response.ok) {
      throw new Error(`Solving failed: ${response.statusText}`);
    }

    return await response.json();
  }

  /**
   * Request next best move hint from backend MRV algorithm
   * @param {number} numRegions 
   * @param {Object} neighbors 
   * @param {Object} currentColors 
   */
  static async getHint(numRegions, neighbors, currentColors = {}) {
    const response = await fetch(`${API_BASE_URL}/hint`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        num_regions: numRegions,
        neighbors: neighbors,
        current_colors: currentColors,
      }),
    });

    if (!response.ok) {
      throw new Error(`Hint request failed: ${response.statusText}`);
    }

    return await response.json();
  }

  /**
   * Validate if a color choice for a region is legal
   * @param {number} regionId 
   * @param {number} color 
   * @param {Object} neighbors 
   * @param {Object} currentColors 
   */
  static async validateMove(regionId, color, neighbors, currentColors = {}) {
    const response = await fetch(`${API_BASE_URL}/validate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        region_id: regionId,
        color: color,
        neighbors: neighbors,
        current_colors: currentColors,
      }),
    });

    if (!response.ok) {
      throw new Error(`Validation request failed: ${response.statusText}`);
    }

    return await response.json();
  }
}
