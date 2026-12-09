      </div>
    `;
  } catch(error) {
    result.innerHTML =
      `<p class="error">${escapeHTML(error.message)}</p>`;
  }
}

function showFinance() {
  content.innerHTML = `
    <h2>Financial Management</h2>

    <section class="panel">
      <h3>Financial Planning Framework</h3>

      <ul>
        <li>Capital expenditure</li>
        <li>Operating expenditure</li>
        <li>Customer revenue and affordability</li>
        <li>Debt and financing costs</li>
        <li>Regulatory investment allowances</li>
        <li>Whole-life cost analysis</li>
      </ul>

      <p class="muted">
        Detailed financial forecasting is planned for
        a future release.
      </p>
    </section>
  `;
}

function showStandards() {
  content.innerHTML = `
    <h2>Asset Management Framework</h2>

    <section class="panel">
      <h3>IAM and ISO 55000 Principles</h3>

      <ul>
        <li>Organisational objectives and strategic alignment</li>
        <li>Strategic Asset Management Planning</li>
        <li>Lifecycle decision-making</li>
        <li>Risk-based investment</li>
        <li>Asset information management</li>
        <li>Performance and value realisation</li>
        <li>Continual improvement</li>
      </ul>

      <p>
        The intended approach is to connect organisational
        objectives to asset management strategies,
        interventions and measurable outcomes.
      </p>

      <p class="muted">
        This section describes design principles.
        It does not establish ISO certification or compliance.
      </p>
    </section>
  `;
}

document.querySelectorAll("nav button").forEach(button=>{
  button.addEventListener("click",()=>{
    showPage(button.dataset.page);
  });
});

showPage("overview");
</script>

</body>
</html>
