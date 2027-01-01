# Government and public record sources

Archive entry points for the families in `familia_marcos.ged`, grouped by
country. Each entry says where to search and which ancestors it targets.
The automated search pipeline (`tools/source_search.py`) records matches in
`reports/findings/`; this file records *where* to look.

## Brazil (São Paulo, the immigration gateway)

The Italian families (Rossini, Beccato, Pantera, Guarnieri, de Grandi) and the
German/Spanish immigrants arrived through the port of Santos and passed the
Hospedaria de Imigrantes in São Paulo. This is the strongest source.

- **Museu da Imigração - Acervo Digital** - <http://museudaimigracao.org.br/acervodigital/>
  Registros de matrícula da Hospedaria (1882-1958), listas de bordo, cartas de
  chamada, fotografias. Free search by first name/surname/nationality/ship/year.
  Search variants: `ROSSIN%`, `BECCAT%`, `PANTE%` (the museum's own guide shows
  `ROSSIN` catches ROSSINI/ROSSINE/ROSSINO).
- **APESP - Arquivo Público do Estado de São Paulo** -
  <https://www.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/hospedaria>
  (Hospedaria books 1882-1973) and
  <https://www.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/lista_passageiros_pesquisa>
  (Santos passenger lists 1888-1978). The site uses Incapsula and blocks
  scripted access; use a browser. Certificates: certidoes@arquivoestado.sp.gov.br,
  (11) 2868-4540.
- **Arquivo Nacional - SIAN** - <https://consulta.an.gov.br/orientacaoDesembarque/1>
  Lists of arrivals: Rio de Janeiro 1873-1963 (RJANRIO 3D / OL), Santos 1891-1982
  (RJANRIO BS), plus the Hospedaria dos Imigrantes fonds.
- **FamilySearch collections** (free account):
  - São Paulo Immigrant Hostelry Records 1882-1925, collection 1967737 (images)
  - São Paulo Immigration Cards 1902-1980, collection 2140223
  - São Paulo Civil Registration 1925-2023, collection 2765317
  - São Paulo Catholic Church Records 1640-2013, collection 2177299
  - São Paulo Burial Records 1858-1977, collection 1639714
- **Hemeroteca Digital Brasileira** - <https://memoria.bn.gov.br>
  Newspapers (Correio Paulistano, A Gazeta, O Estado de S. Paulo) for arrivals,
  marriage/death notices and obituaries.
- **Cemeteries**: Cemitério Vila Mariana and Cemitério São Francisco Xavier
  burial indexes (Ventura Beccato, João Rossini).

## Italy (origin of the Italian families)

- **Portale Antenati** - <https://antenati.cultura.gov.it>
  Civil registers (Napoleonic, Restoration, Italian) by comune and by name.
- **Archivio di Stato di Rovigo** - <https://antenati.cultura.gov.it/archivio/archivio-di-stato-di-rovigo>
  Relevant for Ceregnano (Guarnieri, Barin). It also holds the Emigrant Register
  America (1887-1910) for Boara Polesine and the migration indexes.
- **Archivio di Stato di Padova** - <https://antenati.cultura.gov.it/archivio/archivio-di-stato-di-padova-2>
  Stato civile do Departamento do Brenta, military lists for Rovigo/Padova.
- **Attigliano (Umbria)**: parish and comune civil records for the Rossini family
  (born 1883). **Migliano, Cremona**: comune/parish records for Carolina de Grandi
  (born 1863). **Ceregnano (Rovigo)**: Giacinto Guarnieri (born 1795).

## Spain (Madrid, Daimiel, Barcarrota)

- **PARES** - <https://pares.mcu.es> Archivos Españoles, searchable by name.
- **Archivo de Villa (Madrid)** - municipal census (padrones) 1846-1965 and
  civil registry books from 1840; research room by appointment, index 1881-1955.
- **FamilySearch**:
  - Madrid Municipal Census 1910-1945, collection 5000004
  - Madrid Cemetery Records 1884-2005, collection 5000718
  - Consular Records of Emigrants 1808-1960, collection 1928310 (emigration to Brazil)
  - Soldier Personal Service Files 1835-1981, collection 2558684
- **Registro Civil / Ministerio de Justicia** - literal birth/marriage/death
  certificates (free) for events after 1871.
- **Hemeroteca Digital BNE** - <https://hemerotecadigital.bne.es>.

## Germany (Uemmingen/Bochum, Westfalen)

- **Archion** - <https://www.archion.de> Westphalian church books (paid);
  Uemmingen belongs to Kirchenkreis Bochum.
- **Landeskirchliches Archiv der Ev. Kirche von Westfalen**, Bielefeld.
- **Landesarchiv NRW Personenstandsarchiv Westfalen-Lippe**, Detmold
  (church duplicates and civil registers to 1874), <https://archive.nrw.de>.
- **GEDBAS / CompGen** - <https://gedbas.genealogy.net>.

## How to use this file

1. Pick a person from `reports/source_search.md` (the "Next batch" plan).
2. Open the archive for that person's region and search name variants.
3. Record any real match as JSON in `reports/findings/`, then re-run
   `python3 tools/source_search.py report`.
