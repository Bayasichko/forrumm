function toggleStyle(style) {
    const editor = document.getElementById("editor");
    const selection = window.getSelection();

    if (selection.rangeCount > 0) {
        const range = selection.getRangeAt(0);
        const span = document.createElement("span");

        span.classList.add(style);

        span.appendChild(range.extractContents());
        range.insertNode(span);

        selection.removeAllRanges();
        selection.addRange(range);
    }

    updateButtons();
}

function updateButtons() {
    const buttons = document.querySelectorAll(".toolbar button");
    const selection = window.getSelection();

    if (selection.rangeCount > 0) {
        const range = selection.getRangeAt(0);
        const parentElement = range.commonAncestorContainer.parentElement;

        buttons.forEach(button => {
            const style = button.textContent.toLowerCase();
            button.classList.toggle("active", parentElement.classList.contains(style));
        });
    }
}

function hasTextContent(element) {
    return element.innerText.trim() !== "";
}

function validateForm() {
    const editor = document.getElementById("editor");
    if (!hasTextContent(editor)) {
        document.getElementById("contentError").style.display = "block";
        return false;
    }
    document.getElementById("contentError").style.display = "none";
    saveContent();
    return true;
}

function saveContent() {
    let editorContent = document.getElementById("editor").innerHTML;
    document.getElementById("hiddenContent").value = editorContent;
}

window.onload = function() {
    let oldContent = `{{ form.content.value|default:''|safe }}`;
    if (oldContent.trim()) {
        document.getElementById("editor").innerHTML = oldContent;
    }
}

document.getElementById("editor").addEventListener("input", updateButtons);
document.getElementById("editor").addEventListener("mouseup", updateButtons);
document.getElementById("editor").addEventListener("keyup", updateButtons);