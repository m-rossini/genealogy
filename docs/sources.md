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

Working search pattern (verified by the search agent): the Museu da Imigração
surname box is a substring match with pagination -
<https://www.museudaimigracao.org.br/acervo/registro-de-matricula?sobrenome=ROSSINI>
- try `ROSSIN`, `Beca`, `Pante`. A detail page shows the ship and the whole
family group.

Further leads:
- **Pantera arrival**: 0 hits in the Hospedaria index; Milazzo Pantera died in
  Rio de Janeiro, so try Rio port arrivals (Arquivo Nacional SIAN,
  FamilySearch 2091716 is browse-only).
- **Burials**: Cemitério Vila Mariana for João, Ventura and Lidia; the city's
  Arquivo Histórico does searches on request:
  consultacemiterios.ahm@prefeitura.sp.gov.br.
- **Museu da Imigração research desk**: pesquisa@museudaimigracao.org.br for
  records that need a human.
- **APESP catalogue** (reachable): <http://icaatom.arquivoestado.sp.gov.br>
  describes the Hospedaria fonds but has no person-level entries.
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

Leads verified by the Italy search agent:
- Attigliano: Antenati has the registers
  (<https://antenati.cultura.gov.it/search-registry/?localita=Attigliano>); the
  Stato civile is held by the Archivio di Stato di Viterbo, the parish is
  S. Lorenzo Martire (Diocesi di Terni-Narni-Amelia). Query Nati 1883 for
  Giovanni Rossini and Matrimoni for Cesar + Antonia Rossini.
- Ceregnano: Stato civile italiano at the Tribunale di Rovigo 1871-1912
  (1876 Morti registers include Giacinto Guarnieri's death of 6 Aug 1876);
  parishes S. Martino vescovo, Diocesi di Adria-Rovigo. Antenati:
  <https://antenati.cultura.gov.it/search-registry/?localita=Ceregnano>.
- **"Migliano, Cremona" is probably wrong**: no Migliano exists in Cremona; the
  known Migliano is a frazione of Fosciandora (Lucca) with parish
  S. Michele Arcangelo (Arcidiocesi di Lucca). Verify before ordering records.
- Beccato is a Polesine surname (Ceregnano, Pontecchio Polesine, Adria, Guarda
  Veneta); the Ceregnano event index has an Albino Beccato birth/baptism 1850
  and Zanirato births 1855/1861/1864.
- The GEDCOM already cites a São Paulo Hospedaria matricula for Giuseppe
  Beccato's family (family 51110, book 060, p. 181, 30 Oct 1897) - that record
  usually states the Italian comune of origin and settles the Beccato/De Grandi
  birthplace question (Museu da Imigração acervo digital).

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

Access notes from the sandbox: PARES, FamilySearch, the Ayuntamiento de Madrid
and the BNE Hemeroteca return HTTP 403 to scripted requests - open them in a
browser. Index leads already spotted: Margarita Tengelmann Riudavets is
`LD25-3FN` on FamilySearch; the Merida-Badajoz diocesan index lists a 1877
Barcarrota marriage expediente (Caja 501 exp. 24) for Jose Antonio Gonzalez
Barato and Maria del Carmen Martinez Rubio (the tree says Mata Rubio).

## Germany (Uemmingen/Bochum, Westfalen)

- **Archion** - <https://www.archion.de> Westphalian church books (paid);
  Uemmingen belongs to Kirchenkreis Bochum
  (<https://www.archion.de/de/alle-archive/nordrhein-westfalen/landeskirchliches-archiv-der-evangelischen-kirche-von-westfalen/kirchenkreis-bochum/bochum>).
  Target events: baptism Jan 1853 (Friedrich Wilhelm), marriage 14 Sep 1877
  (Friedrich Wilhelm + Emna Bienhold), baptism 1878 (Wilhelm), marriage
  15 Nov 1852 Weitmar (Diedrich Heinrich + Karolina Kesten), burials 1918,
  1933, 1952.
- **Landeskirchliches Archiv der Ev. Kirche von Westfalen**, Bielefeld.
- **Landesarchiv NRW Personenstandsarchiv Westfalen-Lippe**, Detmold
  (church duplicates and civil registers to 1874), <https://archive.nrw.de>.
  Bochum civil registers: death secondary registers 1874-1938 and marriage
  secondary registers to 1899 are online.
- **Stadtarchiv Bochum** - <https://www.bochum.de/amt44/das-haus/recherche-im-archiv>
  name indexes of births, marriages and deaths as PDFs.
- **FamilySearch Bochum church-book duplicate 1815-1874** - catalog 87811
  (<https://www.familysearch.org/search/catalog/87811>), covers the 1852
  marriage and the 1853 baptism.
- **GEDBAS / CompGen** - <https://gedbas.genealogy.net>.
- Name variants: Tengelmann / Tengelmann-Bienhold / Tengelmann gen. Bienhold;
  Bienhold / Beinhold / Bienholt; Kesten / Kersten / Kestin.
- Caveat: the Kesten dates in the GEDCOM (Johann Kesten) look conflated
  (burial vs birth); verify against the Bochum burial register before trusting.

## Newspapers

Digitized newspaper archives per region. The Brazilian Hemeroteca counters were
actually checked; the page images still need a browser to read.

- **Hemeroteca Digital Brasileira** - <https://memoria.bn.gov.br/hdb/DefaultNew.aspx>
  (free). Observed OCR counters: "Beccato" 1 hit in A Gazeta (SP) 1914-1933
  (<https://memoria.bn.gov.br/docreader/DocReader.aspx?bib=763900&pesq=Beccato>)
  and 21 hits in Correio Paulistano 1940-1949
  (<https://memoria.bn.gov.br/docreader/DocReader.aspx?bib=090972_09&pesq=Beccato>);
  "João Rossini" 422 hits in the 1940s. Refine with "Ventura Beccato",
  Ipiranga, Vila Mariana, and "Pantera" in 1969 Rio papers (Jornal do Brasil,
  Correio da Manhã). O Estado de S. Paulo is paid: <https://acervo.estadao.com.br>.
- **Spain**: Hemeroteca Digital BNE
  (<https://hemerotecadigital.bne.es/hd/es/results?q=Tengelmann>), ABC archive
  (<https://www.abc.es/archivo/buscador/>), La Vanguardia
  (<https://hemeroteca.lavanguardia.com/search.html?q=Tengelmann>). All 403 to
  scripted access.
- **Germany**: zeit.punkt NRW Bochum titles
  (<https://zeitpunkt.nrw/place/view/4843106>: Bochumer Anzeiger 1929-1944,
  Bochumer Kreisblatt 1845-46) for Tengelmann/Bienhold/Kesten around 1918,
  1933, 1952; Deutsches Zeitungsportal
  (<https://deutsche-digitale-bibliothek.de/newspaper>); physical Bochumer
  Anzeiger 1914-45 in the Stadtarchiv Bochum.
- **Italy**: Internet Culturale (<https://www.internetculturale.it>) for
  Beccato/Guarnieri/de Grandi/Rossini; Archivio Storico La Stampa
  (<http://www.archiviolastampa.it>).

## How to use this file

1. Pick a person from `reports/source_search.md` (the "Next batch" plan).
2. Open the archive for that person's region and search name variants.
3. Record any real match as JSON in `reports/findings/`, then re-run
   `python3 tools/source_search.py report`.
