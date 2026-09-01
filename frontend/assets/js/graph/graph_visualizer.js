/**
 * ArogyaGraph AI - Interactive Canvas Knowledge Graph Visualizer
 * Renders 2-hop / 3-hop multi-relational knowledge propagation with smooth 60fps particle physics.
 */

export class GraphVisualizer {
  constructor(canvasElement) {
    this.canvas = canvasElement;
    this.ctx = canvasElement.getContext('2d');
    this.nodes = [];
    this.edges = [];
    this.animationFrameId = null;
    this.width = canvasElement.width || 800;
    this.height = canvasElement.height || 520;
    this.isHovered = false;
    this.hoveredNode = null;

    this.resizeCanvas();
    window.addEventListener('resize', () => this.resizeCanvas());
  }

  resizeCanvas() {
    if (!this.canvas) return;
    const rect = this.canvas.parentElement.getBoundingClientRect();
    this.canvas.width = rect.width;
    this.canvas.height = rect.height;
    this.width = rect.width;
    this.height = rect.height;
  }

  setData(nodesData, edgesData) {
    // Distribute nodes radially
    const centerX = this.width / 2;
    const centerY = this.height / 2;
    const radius = Math.min(this.width, this.height) * 0.38;

    this.nodes = (nodesData || []).map((node, index) => {
      const angle = (index / nodesData.length) * 2 * Math.PI;
      const isCenter = node.type === 'user';
      return {
        ...node,
        x: isCenter ? centerX : centerX + radius * Math.cos(angle),
        y: isCenter ? centerY : centerY + radius * Math.sin(angle),
        vx: (Math.random() - 0.5) * 0.4,
        vy: (Math.random() - 0.5) * 0.4,
        radius: isCenter ? 24 : 16,
      };
    });

    this.edges = edgesData || [];
    this.startAnimation();
  }

  startAnimation() {
    if (this.animationFrameId) {
      cancelAnimationFrame(this.animationFrameId);
    }
    const animate = () => {
      this.updatePhysics();
      this.render();
      this.animationFrameId = requestAnimationFrame(animate);
    };
    animate();
  }

  updatePhysics() {
    for (const node of this.nodes) {
      if (node.type !== 'user') {
        node.x += node.vx;
        node.y += node.vy;

        // Boundary bounce
        if (node.x < 30 || node.x > this.width - 30) node.vx *= -1;
        if (node.y < 30 || node.y > this.height - 30) node.vy *= -1;
      }
    }
  }

  render() {
    this.ctx.clearRect(0, 0, this.width, this.height);

    // Draw Edges
    this.ctx.lineWidth = 1.5;
    for (const edge of this.edges) {
      const src = this.nodes.find((n) => n.id === edge.source);
      const dst = this.nodes.find((n) => n.id === edge.target);
      if (src && dst) {
        this.ctx.strokeStyle = edge.relation === 'RESTRICTS' ? 'rgba(255, 82, 82, 0.4)' : 'rgba(0, 229, 255, 0.35)';
        this.ctx.beginPath();
        this.ctx.moveTo(src.x, src.y);
        this.ctx.lineTo(dst.x, dst.y);
        this.ctx.stroke();
      }
    }

    // Draw Nodes
    for (const node of this.nodes) {
      // Glow
      this.ctx.shadowBlur = 12;
      this.ctx.shadowColor = node.color || '#00E5FF';

      this.ctx.fillStyle = node.color || '#00E5FF';
      this.ctx.beginPath();
      this.ctx.arc(node.x, node.y, node.radius, 0, Math.PI * 2);
      this.ctx.fill();

      // Reset Shadow
      this.ctx.shadowBlur = 0;

      // Label
      this.ctx.fillStyle = '#F8FAFC';
      this.ctx.font = '11px Outfit, sans-serif';
      this.ctx.textAlign = 'center';
      this.ctx.fillText(node.label, node.x, node.y + node.radius + 14);
    }
  }

  destroy() {
    if (this.animationFrameId) {
      cancelAnimationFrame(this.animationFrameId);
    }
  }
}
