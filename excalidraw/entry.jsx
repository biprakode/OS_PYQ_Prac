import { exportToSvg } from "@excalidraw/excalidraw";
window.renderScene = async (scene) => {
  const svg = await exportToSvg({
    elements: scene.elements,
    appState: { exportBackground: true, viewBackgroundColor: "#ffffff", exportWithDarkMode: false },
    files: scene.files || {},
    exportPadding: 20,
  });
  return svg.outerHTML;
};
window.__ready = true;
