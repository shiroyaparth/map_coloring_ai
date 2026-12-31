/**
 * UI Manager Module handling SPA View Switching, API Data Fetching, and Panel Updates
 */

export class UIManager {
  constructor() {
    this.currentView = 'home';
    this.setupNavigation();
  }

  setupNavigation() {
    const navButtons = document.querySelectorAll('.nav-item button');
    navButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const viewTarget = btn.getAttribute('data-view');
        if (viewTarget) {
          this.switchView(viewTarget);
        }
      });
    });
  }

  async switchView(viewName) {
    this.currentView = viewName;

    const titleMap = {
      home: 'Dashboard Overview',
      play: 'Interactive Map Playground',
      leaderboard: 'Global Leaderboard',
      statistics: 'Analytics & Benchmarks',
      about: 'About Map Coloring AI',
    };
    const pageTitle = document.getElementById('pageTitle');
    if (pageTitle) pageTitle.textContent = titleMap[viewName] || 'AI Map Coloring';

    document.querySelectorAll('.nav-item').forEach((item) => {
      const btn = item.querySelector('button');
      if (btn && btn.getAttribute('data-view') === viewName) {
        item.classList.add('active');
      } else {
        item.classList.remove('active');
      }
    });

    document.querySelectorAll('.view-section').forEach((section) => {
      if (section.id === `${viewName}View`) {
        section.classList.add('active');
      } else {
        section.classList.remove('active');
      }
    });

    if (viewName === 'play' && window.appInstance && window.appInstance.renderer) {
      setTimeout(() => {
        window.appInstance.renderer.resize();
        window.appInstance.render();
      }, 50);
    } else if (viewName === 'leaderboard') {
      await this.loadLeaderboard();
    } else if (viewName === 'statistics') {
      await this.loadStatistics();
    }
  }

  async loadLeaderboard() {
    try {
      const response = await fetch('http://127.0.0.1:8000/leaderboard');
      if (!response.ok) return;
      const data = await response.json();

      const tbody = document.querySelector('#leaderboardTable tbody');
      if (tbody) {
        tbody.innerHTML = '';
        data.forEach((entry, idx) => {
          const medal = idx === 0 ? '🥇 1' : (idx === 1 ? '🥈 2' : (idx === 2 ? '🥉 3' : `${idx + 1}`));
          const tr = document.createElement('tr');
          tr.innerHTML = `
            <td>${medal}</td>
            <td>${entry.player_name}</td>
            <td>${entry.difficulty}</td>
            <td>${entry.moves}</td>
            <td>${entry.solve_time_seconds.toFixed(4)}s</td>
          `;
          tbody.appendChild(tr);
        });
      }
    } catch (err) {
      console.error('Failed to load leaderboard:', err);
    }
  }

  async loadStatistics() {
    try {
      const response = await fetch('http://127.0.0.1:8000/statistics');
      if (!response.ok) return;
      const data = await response.json();

      const totalMaps = document.getElementById('statTotalMaps');
      const totalGames = document.getElementById('statTotalGames');
      const aiWins = document.getElementById('statAiWins');
      const avgAiTime = document.getElementById('statAvgAiTime');

      if (totalMaps) totalMaps.textContent = data.total_maps_generated;
      if (totalGames) totalGames.textContent = data.total_games_played;
      if (aiWins) aiWins.textContent = data.ai_wins;
      if (avgAiTime) avgAiTime.textContent = `${data.avg_ai_time.toFixed(4)}s`;
    } catch (err) {
      console.error('Failed to load statistics:', err);
    }
  }

  updatePlayStats(gameState) {
    const modeEl = document.getElementById('statMode');
    const regionsEl = document.getElementById('statRegions');
    const stepsEl = document.getElementById('statSteps');
    const aiTimeEl = document.getElementById('statAiTime');
    const humanTimeEl = document.getElementById('statHumanTime');
    const solvedBanner = document.getElementById('solvedBanner');

    if (modeEl) modeEl.textContent = gameState.aiMode ? 'AI' : 'Human';
    if (regionsEl) regionsEl.textContent = gameState.regionCount || 0;
    if (stepsEl) stepsEl.textContent = gameState.aiSteps || 0;
    if (aiTimeEl) aiTimeEl.textContent = `${(gameState.aiTime || 0).toFixed(2)}s`;
    if (humanTimeEl) humanTimeEl.textContent = `${(gameState.humanTime || 0).toFixed(2)}s`;

    if (solvedBanner) {
      solvedBanner.style.display = gameState.solved ? 'block' : 'none';
    }
  }

  updateSelectedColor(colorIndex) {
    document.querySelectorAll('.color-btn').forEach((btn) => {
      const idx = parseInt(btn.getAttribute('data-color'), 10);
      btn.classList.toggle('selected', idx === colorIndex);
    });
  }
}
