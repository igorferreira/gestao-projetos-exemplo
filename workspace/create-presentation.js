const pptxgen = require('pptxgenjs');
const html2pptx = require('/home/igorferreira/projetos/github/igorferreira/gestao-projetos-exemplo/.claude/skills/pptx/scripts/html2pptx.js');

async function createPresentation() {
  const pptx = new pptxgen();
  pptx.layout = 'LAYOUT_16x9';
  pptx.author = 'Carlos Silveira';
  pptx.title = 'Gestão de Projetos - NEXUS Solutions';
  pptx.subject = 'Portfolio de Projetos 2025';

  // Slide 1: Title
  await html2pptx('slides/slide1-title.html', pptx);

  // Slide 2: Executive Summary
  await html2pptx('slides/slide2-resumo.html', pptx);

  // Slide 3: Project Status with Pie Chart
  const { slide: slide3, placeholders: p3 } = await html2pptx('slides/slide3-status.html', pptx);

  slide3.addChart(pptx.charts.PIE, [{
    name: 'Status',
    labels: ['Concluídos', 'Aguardando Cliente', 'Em Andamento'],
    values: [2, 2, 1]
  }], {
    ...p3[0],
    showPercent: true,
    showLegend: true,
    legendPos: 'b',
    chartColors: ['2ECC71', 'F39C12', '3498DB']
  });

  // Slide 4: Financial Analysis with Bar Chart
  const { slide: slide4, placeholders: p4 } = await html2pptx('slides/slide4-financeiro.html', pptx);

  slide4.addChart(pptx.charts.BAR, [{
    name: 'Valores',
    labels: ['Recebido', 'A Receber'],
    values: [6000, 9000]
  }], {
    ...p4[0],
    barDir: 'col',
    showTitle: true,
    title: 'Distribuição Financeira',
    showLegend: false,
    showCatAxisTitle: true,
    catAxisTitle: 'Categoria',
    showValAxisTitle: true,
    valAxisTitle: 'Valor (R$)',
    valAxisMaxVal: 10000,
    valAxisMinVal: 0,
    valAxisMajorUnit: 2000,
    chartColors: ['1C2833']
  });

  // Slide 5: Project 1
  await html2pptx('slides/slide5-projeto1.html', pptx);

  // Slide 6: Project 2
  await html2pptx('slides/slide6-projeto2.html', pptx);

  // Slide 7: Project 3
  await html2pptx('slides/slide7-projeto3.html', pptx);

  // Slide 8: Methodology
  await html2pptx('slides/slide8-metodologia.html', pptx);

  // Slide 9: Skills
  await html2pptx('slides/slide9-skills.html', pptx);

  // Slide 10: Conclusion
  await html2pptx('slides/slide10-conclusao.html', pptx);

  await pptx.writeFile({ fileName: 'Apresentacao-Gestao-Projetos-NEXUS.pptx' });
  console.log('Presentation created successfully!');
}

createPresentation().catch(console.error);
