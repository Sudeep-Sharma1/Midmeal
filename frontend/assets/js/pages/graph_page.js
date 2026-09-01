/**
 * ArogyaGraph AI - Knowledge Graph Page Controller
 */

import ApiService from '../services/api.js';
import { GraphVisualizer } from '../graph/graph_visualizer.js';

export class GraphPage {
  static visualizer = null;

  static async init() {
    const canvas = document.getElementById('graphCanvas');
    if (!canvas) return;

    this.visualizer = new GraphVisualizer(canvas);

    try {
      const data = await ApiService.getGraphElements();
      this.visualizer.setData(data.nodes, data.edges);
    } catch (err) {
      console.error('Failed to load knowledge graph elements', err);
    }
  }
}
