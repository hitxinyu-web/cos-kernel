---
name: wiki-visual
description: Neural Artifact Layer Operation. Generate premium interactive HTML visuals to bypass the text-bottleneck and provide visual scaffolding for Socratic inquiry.
---

# 🎨 /wiki-visual
**Phase: Sensory Scaffolding (感官支架)**. Transform abstract concepts into high-bandwidth "Neural Artifacts" to support **[[anamnesis]]**.

## 🛠️ Execution Protocol
1. **Target Identification**: Identify the Wiki node that requires visual scaffolding (e.g., [[cielab]], [[lora]], [[dual-replay-principle]]).
2. **Design Specification**:
   - **Aesthetics**: Follow the **Web Application Development** guidelines (vibrant colors, glassmorphism, micro-animations).
   - **Interactivity**: Include sliders, toggles, or dynamic SVG/Canvas elements to allow "Variable Steering."
   - **Performance**: Use Vanilla JS and CSS for zero-dependency portability.
3. **File Creation**:
   - Save to: `visuals/[topic]/[YYYY]/[MM]/[DD]/[filename].html`
   - Include a navigation bar that links back to the source Wiki node.
4. **Knowledge Reciprocity**:
   - Update the source Wiki node's frontmatter or body with a link to the visual artifact: `> [!VISUAL] [View Interactive Scaffolding](../../relative/path/to/visual.html)`.
5. **Logging**: Append the creation event to `wiki/log.md`.

## 💡 Example Patterns
- **3D Distributions**: Use Three.js or Plotly.js for color spaces or latent vectors.
- **Dynamic Workflows**: Use Mermaid.js or SVG animations for cognitive cycles.
- **Concept Simulators**: Build "Throwaway Editors" to let the user play with parameters (e.g., adjusting the intrinsic rank in LoRA).
