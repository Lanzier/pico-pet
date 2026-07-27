const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('electronAPI', {
  showContextMenu: () => ipcRenderer.send('show-context-menu'),
  onFeed: (cb) => ipcRenderer.on('feed', cb),
  onPlay: (cb) => ipcRenderer.on('play', cb),
  onShowStats: (cb) => ipcRenderer.on('show-stats', cb),
});
