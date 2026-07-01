chrome.runtime.onMessage.addListener((msg) => {
    if (msg.gesture === "like") {
        document.querySelector('[aria-label="Like"]')?.click();
    }
});