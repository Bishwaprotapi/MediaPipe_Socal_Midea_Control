const ws = new WebSocket("ws://localhost:8765");

ws.onmessage = (event) => {
    chrome.tabs.query({}, tabs => {
        tabs.forEach(tab => {
            chrome.tabs.sendMessage(tab.id, {gesture: event.data});
        });
    });
};