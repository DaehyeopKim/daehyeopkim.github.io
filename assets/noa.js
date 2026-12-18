const map = document.querySelector(".noa-map");
const preview = document.querySelector("#room-preview");
let activeRoom = null;
let pinned = false;

function keepPreviewInView() {
  if (preview.hidden) return;

  preview.style.removeProperty("--preview-offset");
  const { top, bottom } = preview.getBoundingClientRect();
  const offset = Math.max(12 - top, Math.min(0, window.innerHeight - 12 - bottom));
  preview.style.setProperty("--preview-offset", `${offset}px`);
}

function closePreview() {
  activeRoom?.setAttribute("aria-expanded", "false");
  activeRoom = null;
  preview.hidden = true;
  pinned = false;
}

function showPreview(button) {
  if (activeRoom === button) return;

  closePreview();
  const room = document.getElementById(button.dataset.room);
  preview.replaceChildren(room.content.cloneNode(true));
  preview.dataset.room = button.dataset.room;
  preview.hidden = false;
  keepPreviewInView();
  button.setAttribute("aria-expanded", "true");
  activeRoom = button;
}

for (const button of map.querySelectorAll(".map-room")) {
  button.addEventListener("pointerenter", (event) => {
    if (event.pointerType === "mouse") showPreview(button);
  });

  button.addEventListener("pointerleave", (event) => {
    if (activeRoom === button && !pinned && !preview.contains(event.relatedTarget)) closePreview();
  });

  button.addEventListener("click", () => {
    if (activeRoom === button && pinned) {
      closePreview();
      return;
    }
    showPreview(button);
    pinned = true;
  });
}

preview.addEventListener("pointerleave", (event) => {
  if (!pinned && !activeRoom?.contains(event.relatedTarget)) closePreview();
});

document.addEventListener("click", (event) => {
  if (!map.contains(event.target)) closePreview();
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closePreview();
});

window.addEventListener("resize", keepPreviewInView);
window.addEventListener("scroll", keepPreviewInView, { passive: true });
