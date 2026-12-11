
// HANUMAN CHALISA - READING CONTROLS

// 1. Select the HTML elements
const verseContainer = document.getElementById("verseContainer");
const increaseButton = document.getElementById("increaseFont");
const decreaseButton = document.getElementById("decreaseFont");
const progressBar = document.getElementById("readingProgress");

// 2. Set the initial font size
let fontSize = 24;

// 3. Increase Hindi verse font size
increaseButton.addEventListener("click", function () {
    if (fontSize < 40) {
        fontSize += 2;

        verseContainer.style.setProperty(
            "--verse-font-size",
            fontSize + "px"
        );
    }
});

// 4. Decrease Hindi verse font size
decreaseButton.addEventListener("click", function () {
    if (fontSize > 18) {
        fontSize -= 2;

        verseContainer.style.setProperty(
            "--verse-font-size",
            fontSize + "px"
        );
    }
});

// 5. Calculate reading progress
function updateReadingProgress() {

    const scrollableHeight =
        document.documentElement.scrollHeight - window.innerHeight;

    const scrollPosition = window.scrollY;

    let progress = 0;

    if (scrollableHeight > 0) {
        progress = (scrollPosition / scrollableHeight) * 100;
    }

    // Keep progress between 0 and 100
    progress = Math.min(100, Math.max(0, progress));

    progressBar.style.width = progress + "%";
}

// 6. Update progress whenever the reader scrolls
window.addEventListener("scroll", updateReadingProgress);

// 7. Calculate initial progress when the page loads
updateReadingProgress();
