// Quiet bot check for the lead forms. Visitors never see it or answer anything.
// It adds a hidden box that only bots fill in, and notes how long the page was
// open. The forms' Apps Script reads both and sets aside automated entries.
(function () {
  var opened = Date.now();
  var box = null;

  function addBox() {
    if (box) return;
    var wrap = document.createElement('div');
    wrap.setAttribute('aria-hidden', 'true');
    wrap.style.cssText = 'position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden;';
    var label = document.createElement('label');
    label.textContent = 'Leave this box empty';
    box = document.createElement('input');
    box.type = 'text';
    box.name = 'guard_extra';
    box.tabIndex = -1;
    box.autocomplete = 'off';
    box.setAttribute('data-1p-ignore', '');
    box.setAttribute('data-lpignore', 'true');
    box.setAttribute('data-bwignore', '');
    label.appendChild(box);
    wrap.appendChild(label);
    // Inside the form when there is one, since bots fill forms field by field.
    (document.querySelector('form') || document.querySelector('main') || document.body).appendChild(wrap);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addBox);
  else addBox();

  // Call with the data about to be sent. Returns the same object.
  window.formGuard = function (data) {
    data.guardMs = Date.now() - opened;
    data.guardExtra = box ? box.value : '';
    return data;
  };
})();
