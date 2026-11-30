<?xml version="1.0" encoding="UTF-8"?>
<!-- RA5 · Conversió amb XSLT 1.0: incidencies.xml -> informe HTML (sense JavaScript) -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" encoding="UTF-8" indent="yes"/>
  <xsl:key name="perPrio" match="incidencia[normalize-space(descripcio) and not(contains(data_registre,'2064')) and not(contains(data_inici,'2064'))]" use="prioritat"/>
  <xsl:key name="perTipus" match="incidencia[normalize-space(descripcio) and not(contains(data_registre,'2064')) and not(contains(data_inici,'2064'))]" use="equip/tipus"/>
  <xsl:key name="perUbicacio" match="incidencia[normalize-space(descripcio) and not(contains(data_registre,'2064')) and not(contains(data_inici,'2064'))]" use="equip/ubicacio"/>

  <xsl:template match="/incidencies">
    <xsl:variable name="v" select="incidencia[normalize-space(descripcio) and not(contains(data_registre,'2064')) and not(contains(data_inici,'2064'))]"/>
    <xsl:variable name="total" select="count($v)"/>
    <html lang="ca">
      <head>
        <meta charset="utf-8"/>
        <title>Informe d'incidències TIC · XSLT</title>
        <style>
          body{font-family:Segoe UI,Arial,sans-serif;background:#0b1020;color:#e6e9f5;margin:0;padding:32px}
          h1{margin:0 0 4px;color:#5eead4} h2{color:#a78bfa;margin-top:36px}
          .sub{color:#8b93b5;margin-bottom:24px}
          .kpis{display:flex;gap:16px;flex-wrap:wrap}
          .kpi{background:#141b34;border:1px solid #2a3566;border-radius:14px;padding:16px 22px;min-width:150px}
          .kpi b{display:block;font-size:30px;color:#fff}
          table{border-collapse:collapse;width:100%;max-width:900px;background:#141b34}
          th,td{padding:9px 14px;text-align:left;border-bottom:1px solid #222c55}
          th{background:#1d2850;color:#8b93b5;font-size:12px;text-transform:uppercase}
          .bar{height:10px;background:#38bdf8;border-radius:5px}
          .crit{color:#fb7185}
          footer{margin-top:40px;color:#8b93b5;font-size:13px}
        </style>
      </head>
      <body>
        <h1>Informe d'incidències TIC</h1>
        <div class="sub">Generat només amb XSLT a partir de incidencies.xml · Grup G6 · ITB</div>

        <div class="kpis">
          <div class="kpi"><b><xsl:value-of select="$total"/></b>Incidències</div>
          <div class="kpi"><b class="crit"><xsl:value-of select="count($v[prioritat='Crítica'])"/></b>Crítiques</div>
          <div class="kpi"><b><xsl:value-of select="count($v[starts-with(operatiu,'No')])"/></b>Equips inutilitzats</div>
          <div class="kpi"><b><xsl:value-of select="format-number(sum($v/grau_afectacio) div $total,'0.00')"/></b>Afectació mitjana (1-5)</div>
        </div>

        <h2>Per prioritat</h2>
        <table>
          <tr><th>Prioritat</th><th>Nre</th><th>%</th><th></th></tr>
          <xsl:for-each select="incidencia[generate-id()=generate-id(key('perPrio',prioritat)[1])]">
            <xsl:sort select="count(key('perPrio',prioritat))" data-type="number" order="descending"/>
            <xsl:variable name="n" select="count(key('perPrio',prioritat))"/>
            <tr>
              <td><xsl:value-of select="prioritat"/></td>
              <td><xsl:value-of select="$n"/></td>
              <td><xsl:value-of select="format-number($n div $total,'0.0%')"/></td>
              <td style="width:40%"><div class="bar" style="width:{round($n div $total * 250)}%"></div></td>
            </tr>
          </xsl:for-each>
        </table>

        <h2>Per tipus d'equip</h2>
        <table>
          <tr><th>Equip</th><th>Nre</th><th>%</th><th></th></tr>
          <xsl:for-each select="incidencia[generate-id()=generate-id(key('perTipus',equip/tipus)[1])]">
            <xsl:sort select="count(key('perTipus',equip/tipus))" data-type="number" order="descending"/>
            <xsl:variable name="n" select="count(key('perTipus',equip/tipus))"/>
            <tr>
              <td><xsl:value-of select="equip/tipus"/></td>
              <td><xsl:value-of select="$n"/></td>
              <td><xsl:value-of select="format-number($n div $total,'0.0%')"/></td>
              <td style="width:40%"><div class="bar" style="width:{round($n div $total * 600)}%"></div></td>
            </tr>
          </xsl:for-each>
        </table>

        <h2>Top 5 ubicacions</h2>
        <table>
          <tr><th>Ubicació</th><th>Nre</th></tr>
          <xsl:for-each select="incidencia[generate-id()=generate-id(key('perUbicacio',equip/ubicacio)[1])]">
            <xsl:sort select="count(key('perUbicacio',equip/ubicacio))" data-type="number" order="descending"/>
            <xsl:if test="position() &lt;= 5">
              <tr><td><xsl:value-of select="equip/ubicacio"/></td><td><xsl:value-of select="count(key('perUbicacio',equip/ubicacio))"/></td></tr>
            </xsl:if>
          </xsl:for-each>
        </table>

        <h2>Primeres 10 incidències crítiques</h2>
        <table>
          <tr><th>ID</th><th>Ubicació</th><th>Equip</th><th>Descripció</th></tr>
          <xsl:for-each select="$v[prioritat='Crítica']">
            <xsl:if test="position() &lt;= 10">
              <tr>
                <td><xsl:value-of select="@id"/></td>
                <td><xsl:value-of select="equip/ubicacio"/></td>
                <td><xsl:value-of select="equip/tipus"/></td>
                <td><xsl:value-of select="descripcio"/></td>
              </tr>
            </xsl:if>
          </xsl:for-each>
        </table>

        <footer>Transformació XSLT 1.0 · Mòdul 0373 Llenguatges de Marques · RA5</footer>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
