// Shared by every branch page. The page says which branch it is:
//   <main id="branch" class="right" data-branch="mathematics">
{
  const branch = document.getElementById("branch");
  const list = branch.querySelector("ol");
  const left = branch.classList.contains("left");

  // one <li> per event, oldest first
  for (const e of LIBRARY[branch.dataset.branch]) {
    const li = document.createElement("li");
    li.className = "event";
    li.id = e.id;
    const box = document.createElement("div");
    const title = document.createElement("h2");
    title.textContent = e.title;
    const year = document.createElement("p");
    year.className = "year";
    year.textContent = e.year + " " + e.scale;
    box.append(title, year);
    li.append(box);
    list.append(li);
  }

  // A normal mouse wheel moves sideways along the branch
  branch.addEventListener("wheel", (event) => {
    if (event.ctrlKey || Math.abs(event.deltaX) > Math.abs(event.deltaY)) return;
    event.preventDefault();
    const step = event.deltaMode === 1 ? event.deltaY * 30 : event.deltaY;
    branch.scrollLeft += left ? -step : step;
  }, { passive: false });

  branch.focus({ preventScroll: true });   // arrow keys work straight away
}
