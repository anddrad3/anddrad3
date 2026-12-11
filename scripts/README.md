# Cards do perfil

`.github/workflows/profile-cards.yml` gera os três SVGs diretamente da API do GitHub com a action fixada por SHA. Agenda: a cada três horas, minuto 17 UTC; também há execução manual. GitHub pode atrasar o agendamento. Não requer PAT nem serviço pago.

`profile-cards.py` valida os três resultados antes de gravar, resolve animações no quadro final e registra `profile/updated.json`. `profile-readme.py` altera somente os hashes nas URLs e o bloco delimitado de atualização do README mais recente. O hash evita reutilizar a URL anterior quando o SVG muda. Falhas preservam o último conjunto publicado; consultar Actions → Update profile cards.

Commit contributions do ano e total do calendário são métricas diferentes. Linguagens vêm do código público reconhecido pelo GitHub; a lista de tecnologias do perfil é editorial. Ranking é cálculo do gerador. Streak pode ser zero; não inventar contribuições, dias ou níveis. Imagens servidas pelo próprio repositório, sem esperar consulta de API ao abrir o perfil.

O portfólio aparece primeiro na estante e mantém o destaque grande acima das tecnologias. Preservar ambos ao reorganizar projetos.

## GIF do portfólio na estante

Reutilizar literalmente `../assets/projetos/livro-matheus-andrade.gif` do destaque (no README da raiz: `./assets/projetos/livro-matheus-andrade.gif`). Usar somente `height="200"`, sem width simultâneo: o GitHub pode acrescentar fundo e aspect-ratio ao player quando recebe as duas medidas. GIF e estante.svg devem ficar em links separados, pois o player de imagens animadas pode esconder o GIF quando há duas imagens no mesmo link. Não achatar a transparência nem gerar uma cópia raster.
