/* NYC Organic Library — The Library (content catalog view)
   Tabs, search/filter, cross-reference jumps, and document switching.
   Everything is server-rendered; this file only handles browsing. */

(function () {
  "use strict";

  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('[role="tabpanel"]'));
  var panelByName = {};
  var tabNameByPanelId = {};
  var docLinks = Array.prototype.slice.call(document.querySelectorAll("[data-doc-link]"));
  var docPanes = Array.prototype.slice.call(document.querySelectorAll(".doc-pane[data-doc]"));
  var activeDocByGroup = {};
  var highlightTimer = null;
  var firstRun = true;

  function scrollToEl(el, smooth) {
    if (!el) return;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    /* "instant" ignores CSS scroll-behavior:smooth, so first paint lands directly on the record. */
    el.scrollIntoView({ behavior: smooth && !reduce ? "smooth" : "instant", block: "start" });
  }

  tabs.forEach(function (tab) {
    var panelId = tab.getAttribute("aria-controls");
    panelByName[tab.getAttribute("data-tab")] = document.getElementById(panelId);
    tabNameByPanelId[panelId] = tab.getAttribute("data-tab");
  });

  function setHash(hash) {
    try {
      window.history.replaceState(null, "", hash ? "#" + hash : window.location.pathname + window.location.search);
    } catch (err) {
      /* file:// or sandboxed contexts may refuse history updates; browsing still works */
    }
  }

  function findDocPane(path) {
    for (var i = 0; i < docPanes.length; i++) {
      if (docPanes[i].getAttribute("data-doc") === path) return docPanes[i];
    }
    return null;
  }

  function activateDoc(path, updateHash) {
    if (updateHash === undefined) updateHash = true;
    var target = findDocPane(path);
    if (!target) return false;
    var group = target.getAttribute("data-doc-group");
    activeDocByGroup[group] = path;

    docPanes.forEach(function (pane) {
      pane.hidden = pane !== target;
    });
    docLinks.forEach(function (link) {
      if (link.getAttribute("data-doc-link") === path) {
        link.setAttribute("aria-current", "true");
      } else {
        link.removeAttribute("aria-current");
      }
    });
    if (updateHash) setHash("doc=" + path);
    return true;
  }

  function ensureDoc(group) {
    if (activeDocByGroup[group]) {
      activateDoc(activeDocByGroup[group], false);
      return;
    }
    for (var i = 0; i < docLinks.length; i++) {
      if (docLinks[i].getAttribute("data-doc-group") === group) {
        activateDoc(docLinks[i].getAttribute("data-doc-link"), false);
        return;
      }
    }
  }

  function activateTab(name, updateHash) {
    if (updateHash === undefined) updateHash = true;
    if (!panelByName[name]) name = "overview";

    tabs.forEach(function (tab) {
      var on = tab.getAttribute("data-tab") === name;
      tab.setAttribute("aria-selected", on ? "true" : "false");
      tab.tabIndex = on ? 0 : -1;
    });
    panels.forEach(function (panel) {
      panel.hidden = tabNameByPanelId[panel.id] !== name;
    });

    if (name === "starter" || name === "method") ensureDoc(name);
    if (updateHash) setHash("tab=" + name);
  }

  /* Filters ---------------------------------------------------------------- */

  function applyFilters(panel) {
    var input = panel.querySelector("[data-search-input]");
    var query = input ? input.value.trim().toLowerCase() : "";
    var selects = Array.prototype.slice.call(panel.querySelectorAll("select[data-filter]"));
    var cards = panel.querySelectorAll("[data-record]");
    var visible = 0;

    Array.prototype.forEach.call(cards, function (card) {
      var show = true;
      if (query && (card.getAttribute("data-search") || "").indexOf(query) === -1) {
        show = false;
      }
      if (show) {
        for (var i = 0; i < selects.length; i++) {
          var select = selects[i];
          if (!select.value) continue;
          var key = select.getAttribute("data-filter");
          var values = (card.getAttribute("data-" + key) || "").split("|");
          if (values.indexOf(select.value) === -1) {
            show = false;
            break;
          }
        }
      }
      card.hidden = !show;
      if (show) visible++;
    });

    var countEl = panel.querySelector("[data-count]");
    if (countEl) {
      var total = countEl.getAttribute("data-total");
      var label = countEl.getAttribute("data-label");
      countEl.textContent = "Showing " + visible + " of " + total + " " + label;
    }
    var emptyEl = panel.querySelector("[data-empty]");
    if (emptyEl) emptyEl.hidden = visible !== 0;
  }

  function clearFilters(panel) {
    var input = panel.querySelector("[data-search-input]");
    if (input) input.value = "";
    Array.prototype.forEach.call(panel.querySelectorAll("select[data-filter]"), function (select) {
      select.value = "";
    });
    applyFilters(panel);
  }

  panels.forEach(function (panel) {
    if (!panel.querySelector("[data-record]")) return;
    var input = panel.querySelector("[data-search-input]");
    if (input) {
      input.addEventListener("input", function () {
        applyFilters(panel);
      });
    }
    Array.prototype.forEach.call(panel.querySelectorAll("select[data-filter]"), function (select) {
      select.addEventListener("change", function () {
        applyFilters(panel);
      });
    });
    var clearBtn = panel.querySelector("[data-clear]");
    if (clearBtn) {
      clearBtn.addEventListener("click", function () {
        clearFilters(panel);
        if (input) input.focus();
      });
    }
  });

  /* Cross-reference jumps -------------------------------------------------- */

  function focusRecord(id, updateHash, doScroll, smooth) {
    if (updateHash === undefined) updateHash = true;
    if (doScroll === undefined) doScroll = true;
    if (smooth === undefined) smooth = true;
    var tabName = { F: "facts", I: "ideas", S: "sources" }[id.charAt(0)];
    if (!tabName) return;
    var panel = panelByName[tabName];
    var card = document.getElementById("card-" + id);
    if (!panel || !card) return;

    activateTab(tabName, false);
    clearFilters(panel);

    Array.prototype.forEach.call(card.querySelectorAll("details"), function (detail) {
      detail.open = true;
    });

    Array.prototype.forEach.call(document.querySelectorAll(".card.is-target"), function (other) {
      other.classList.remove("is-target");
    });
    card.classList.add("is-target");
    if (highlightTimer) window.clearTimeout(highlightTimer);
    highlightTimer = window.setTimeout(function () {
      card.classList.remove("is-target");
    }, 2800);

    card.setAttribute("tabindex", "-1");
    try {
      card.focus({ preventScroll: true });
    } catch (err) {
      /* older engines ignore focus options */
    }
    if (doScroll) scrollToEl(card, smooth);
    if (updateHash) setHash(id);
  }

  document.addEventListener("click", function (event) {
    var target = event.target;
    if (!target || !target.closest) return;

    var xref = target.closest("a.xref");
    if (xref) {
      var href = xref.getAttribute("href") || "";
      var id = href.charAt(0) === "#" ? href.slice(1) : "";
      if (/^[FIS]-\d{4}$/.test(id)) {
        event.preventDefault();
        focusRecord(id, true, true);
      }
      return;
    }

    var docLink = target.closest("[data-doc-link]");
    if (docLink) {
      event.preventDefault();
      var path = docLink.getAttribute("data-doc-link");
      var group = docLink.getAttribute("data-doc-group");
      activateTab(group, false);
      activateDoc(path, true);
      scrollToEl(document.getElementById("doc-layout-" + group), true);
    }
  });

  /* Tabs ------------------------------------------------------------------- */

  tabs.forEach(function (tab, index) {
    tab.addEventListener("click", function () {
      var name = tab.getAttribute("data-tab");
      activateTab(name, true);
      scrollToEl(panelByName[name], true);
    });
    tab.addEventListener("keydown", function (event) {
      var key = event.key;
      if (key !== "ArrowRight" && key !== "ArrowLeft" && key !== "Home" && key !== "End") return;
      event.preventDefault();
      var next = index;
      if (key === "ArrowRight") next = (index + 1) % tabs.length;
      if (key === "ArrowLeft") next = (index - 1 + tabs.length) % tabs.length;
      if (key === "Home") next = 0;
      if (key === "End") next = tabs.length - 1;
      tabs[next].focus();
      activateTab(tabs[next].getAttribute("data-tab"), true);
    });
  });

  /* Hash routing ----------------------------------------------------------- */

  function handleHash() {
    var raw = window.location.hash ? window.location.hash.slice(1) : "";
    var hash = raw;
    try {
      hash = decodeURIComponent(raw);
    } catch (err) {
      /* keep the raw fragment */
    }
    var smooth = !firstRun;
    if (!hash) {
      activateTab("overview", false);
      return;
    }
    if (hash.indexOf("tab=") === 0) {
      var name = hash.slice(4);
      var resolved = panelByName[name] ? name : "overview";
      activateTab(resolved, false);
      scrollToEl(panelByName[resolved], smooth);
      return;
    }
    if (hash.indexOf("doc=") === 0) {
      var path = hash.slice(4);
      var pane = findDocPane(path);
      if (pane) {
        var group = pane.getAttribute("data-doc-group");
        activateTab(group, false);
        activateDoc(path, false);
        scrollToEl(document.getElementById("doc-layout-" + group), smooth);
      } else {
        activateTab("starter", false);
      }
      return;
    }
    if (/^[FIS]-\d{4}$/.test(hash)) {
      focusRecord(hash, false, true, smooth);
      return;
    }
    /* Unknown fragment (for example #catalog from the skip link): leave the view alone. */
  }

  window.addEventListener("hashchange", handleHash);

  if (window.location.hash) {
    handleHash();
  } else {
    activateTab("overview", false);
  }
  firstRun = false;
})();
