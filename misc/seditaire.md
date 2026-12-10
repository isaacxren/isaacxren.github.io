---
layout: with-nav-no-title
title: Seditaire
---

{%- capture readme -%}
{% include seditaire/README.md %}
{%- endcapture -%}
{%- comment -%}
    Temporary patch for the Rouge highlighter bug: replace `:` with `: `
{%- endcomment -%}
{{ readme | replace: ":", ": " | replace: '"/', '"https://raw.githubusercontent.com/th-rtyf-re/seditaire/main/' | replace: '(/', '(https://github.com/th-rtyf-re/seditaire/blob/main/'}}