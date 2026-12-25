/* Portfolio home page: choosing a topic lights up everything that has to be learned before it. */
(function () {
  const map = document.querySelector(".map"); if (!map) return;
  const select = map.querySelector("select"), need = map.querySelector(".need");
  const edges = [...map.querySelectorAll(".edges path")], nodes = [...map.querySelectorAll(".nodes g")];
  function before(id, found = new Set()) {
    edges.forEach(e => { if (e.dataset.b === id && !found.has(e.dataset.a)) { found.add(e.dataset.a); before(e.dataset.a, found); } });
    return found;
  }
  function show(id) {
    const pre = before(id), path = new Set([...pre, id]);
    nodes.forEach(n => n.setAttribute("class", n.dataset.id === id ? "pick" : pre.has(n.dataset.id) ? "on" : ""));
    edges.forEach(e => e.classList.toggle("on", path.has(e.dataset.a) && path.has(e.dataset.b)));
    const names = nodes.filter(n => pre.has(n.dataset.id)).map(n => n.querySelector("title").textContent);
    need.querySelector("span").textContent = names.length ? map.dataset.pre : map.dataset.none;
    need.querySelector("strong").textContent = names.join(", ");
    select.value = id;
  }
  select.addEventListener("change", () => show(select.value));
  nodes.forEach(n => n.addEventListener("click", () => show(n.dataset.id)));
  show(select.value);
})();
