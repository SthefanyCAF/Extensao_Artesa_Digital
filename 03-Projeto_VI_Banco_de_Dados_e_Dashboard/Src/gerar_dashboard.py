"""Gera o painel para CELULAR (um arquivo HTML, coluna única, letras grandes, funciona offline) a partir do banco SQLite
e, se o Playwright estiver instalado, a versão estática em imagem (para consulta sem internet).

É a réplica do painel do Power BI feita para este repositório: o .pbix real NÃO é versionado (ver .gitignore e Docs).
O painel responde às quatro perguntas do negócio: quanto fatura, o que mais vende, de onde vêm as vendas, qual produto dá mais lucro.

Uso (na pasta do capítulo):   python Src/gerar_dashboard.py            (só o HTML)
                              python Src/gerar_dashboard.py --png      (HTML + imagem; precisa de playwright)
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import criar_banco  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
HTML = RAIZ / "03-Dashboard" / "painel_celular.html"
PNG = RAIZ / "Docs" / "imagens" / "painel_celular.png"


def dados(con):
    q = lambda sql: [list(r) for r in con.execute(sql).fetchall()]   # noqa: E731
    return {
        "vendas": q("SELECT pedido, ano_mes, codigo_produto, quantidade, valor_total, sobra_estimada, canal_venda FROM vw_vendas_detalhe ORDER BY id_venda"),
        "produtos": q("SELECT codigo_produto, produto, preco_venda, custo_producao, margem_atual, situacao FROM vw_margem_produto ORDER BY margem_atual DESC"),
        "mei": q("SELECT ano, acumulado, limite, pct_limite, projecao, pct_projecao, faixa, consequencia, ultima_venda FROM vw_limite_mei ORDER BY ano"),
        "notas_pendentes": con.execute("SELECT COUNT(*) FROM vw_notas_pendentes").fetchone()[0],
        "estoque_repor": [r[0] for r in con.execute("SELECT material FROM vw_estoque_situacao WHERE situacao = 'REPOR'")],
        "posicao": con.execute("SELECT MAX(data_venda) FROM Vendas").fetchone()[0],
        "margem_meta": con.execute("SELECT valor FROM Parametros WHERE chave='margem_desejada'").fetchone()[0],
    }


MODELO = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Painel do Ateliê Ponto Feito (dados fictícios)</title>
<style>
:root{--fundo:#F6EFE3;--tinta:#16343F;--petroleo:#1F4E5F;--laranja:#D9661F;--cinza:#6B7C83;--linha:#E2D6C2;--cartao:#FFFFFF;--ok:#2E7D4F;--atencao:#B7791F;--ruim:#B3402A}
*{box-sizing:border-box}
body{margin:0;background:var(--fundo);color:var(--tinta);font:18px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
main{max-width:480px;margin:0 auto;padding:16px}
h1{font-size:24px;margin:0 0 2px;color:var(--petroleo)}
.sub{color:var(--cinza);font-size:16px;margin:0 0 14px}
.aviso{background:#FFF4DC;border:1px solid #E8C87A;border-radius:10px;padding:10px 12px;font-size:16px;margin-bottom:14px}
label{display:block;font-weight:700;margin-bottom:4px}
select{width:100%;font-size:20px;padding:10px;border-radius:10px;border:2px solid var(--petroleo);background:#fff;color:var(--tinta)}
.cartoes{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0}
.cartao{background:var(--cartao);border-radius:14px;padding:12px 14px;border:1px solid var(--linha)}
.cartao.largo{grid-column:1/3}
.cartao small{display:block;color:var(--cinza);font-size:15px}
.cartao b{font-size:28px;color:var(--petroleo)}
section{background:var(--cartao);border:1px solid var(--linha);border-radius:14px;padding:14px;margin:14px 0}
h2{font-size:21px;margin:0 0 2px;color:var(--petroleo)}
.pergunta{color:var(--cinza);font-size:16px;margin:0 0 10px}
.linha{display:grid;grid-template-columns:64px 1fr 118px;gap:8px;align-items:center;margin:7px 0;font-size:16px}
.linha.nome{grid-template-columns:1fr auto}
.linha .rot{overflow-wrap:anywhere}
.barra{height:16px;background:#EEE5D3;border-radius:8px;overflow:hidden}
.barra i{display:block;height:100%;background:var(--petroleo)}
.barra i.l{background:var(--laranja)}
.val{font-weight:700;white-space:nowrap;text-align:right}
.abas{display:flex;gap:6px;margin-bottom:8px}
.abas button{flex:1;font-size:16px;padding:9px 4px;border-radius:10px;border:2px solid var(--petroleo);background:#fff;color:var(--petroleo);font-weight:700}
.abas button.on{background:var(--petroleo);color:#fff}
.faixa{display:inline-block;padding:3px 10px;border-radius:99px;color:#fff;font-weight:700;font-size:16px}
.mei-barra{position:relative;height:26px;background:linear-gradient(90deg,#2E7D4F 0 70%,#B7791F 70% 90%,#D9661F 90% 100%);border-radius:13px;margin:10px 0}
.mei-barra i{position:absolute;top:-4px;bottom:-4px;width:5px;background:var(--tinta);border-radius:3px}
.ok{color:var(--ok)}.ruim{color:var(--ruim)}
.rodape{color:var(--cinza);font-size:14px;margin:18px 0 8px}
.alerta{display:flex;justify-content:space-between;padding:8px 0;border-top:1px solid var(--linha);font-size:17px}
.alerta:first-of-type{border-top:0}
</style>
</head>
<body>
<main>
<h1>Ateliê Ponto Feito</h1>
<p class="sub">Painel do negócio · vendas até <span id="posicao"></span></p>
<div class="aviso"><b>Dados fictícios.</b> Este painel é uma demonstração: o ateliê, os produtos e os valores não existem.</div>

<label for="periodo">Período</label>
<select id="periodo"></select>

<div class="cartoes">
  <div class="cartao largo"><small>Faturamento</small><b id="c_fat"></b></div>
  <div class="cartao"><small>Pedidos</small><b id="c_ped"></b></div>
  <div class="cartao"><small>Ticket médio</small><b id="c_tic"></b></div>
</div>

<section><h2>Quanto eu faturo?</h2><p class="pergunta">Faturamento mês a mês</p><div id="meses"></div></section>

<section><h2>O que mais vendo?</h2><p class="pergunta">As 5 peças que mais saem</p>
<div class="abas" id="abas"><button data-k="u" class="on">Unidades</button><button data-k="f">Faturamento</button><button data-k="s">Sobra</button></div>
<div id="top"></div></section>

<section><h2>De onde vêm as minhas vendas?</h2><p class="pergunta">Só as vendas com origem anotada (a partir de 10/04/2026)</p><div id="origem"></div></section>

<section><h2>Qual peça dá mais lucro?</h2><p class="pergunta">Margem de cada peça no preço de hoje (meta: <span id="meta"></span>)</p><div id="margem"></div></section>

<section><h2>Limite do MEI em 2026</h2><p class="pergunta">Quanto já vendi do que posso vender no ano</p><div id="mei"></div></section>

<section><h2>Avisos</h2><div id="avisos"></div></section>

<p class="rodape">Dados FICTÍCIOS · gerado por Src/gerar_dashboard.py a partir do banco SQLite do Projeto VI. Não substitui orientação contábil.</p>
</main>
<script>
const D = __DADOS__;
const brl = v => 'R$ ' + v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2});
const pct = (v,c=1) => (v*100).toLocaleString('pt-BR',{minimumFractionDigits:c,maximumFractionDigits:c}) + '%';
const nomeMes = m => ['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'][+m.slice(5)-1] + '/' + m.slice(2,4);
const nomes = Object.fromEntries(D.produtos.map(p => [p[0], p[1]]));
const V = D.vendas.map(r => ({ped:r[0], mes:r[1], cod:r[2], q:r[3], v:r[4], s:r[5], canal:r[6]}));
const meses = [...new Set(V.map(r => r.mes))].sort();
const anos = [...new Set(meses.map(m => m.slice(0,4)))];
let modo = 'u';
const sel = document.getElementById('periodo');
sel.innerHTML = '<option value="">Todo o período</option>' + anos.map(a => '<option value="'+a+'">Ano de '+a+'</option>').join('') +
  meses.slice().reverse().map(m => '<option value="'+m+'">'+nomeMes(m)+'</option>').join('');
document.getElementById('posicao').textContent = D.posicao.split('-').reverse().join('/');
document.getElementById('meta').textContent = pct(D.margem_meta,0);
const barra = (p, cls) => '<div class="barra"><i class="'+(cls||'')+'" style="width:'+Math.max(2,Math.min(100,p*100))+'%"></i></div>';
function desenhar(){
  const f = sel.value, vs = V.filter(r => !f || r.mes.startsWith(f));
  const fat = vs.reduce((a,r)=>a+r.v,0), ped = new Set(vs.map(r=>r.ped)).size;
  document.getElementById('c_fat').textContent = brl(fat);
  document.getElementById('c_ped').textContent = ped.toLocaleString('pt-BR');
  document.getElementById('c_tic').textContent = ped ? brl(fat/ped) : '–';
  // meses
  const porMes = {}; vs.forEach(r => porMes[r.mes] = (porMes[r.mes]||0)+r.v);
  const ms = Object.keys(porMes).sort(), mx = Math.max(...Object.values(porMes), 1);
  document.getElementById('meses').innerHTML = ms.map(m => '<div class="linha"><span class="rot">'+nomeMes(m)+'</span>'+barra(porMes[m]/mx)+'<span class="val">'+brl(porMes[m])+'</span></div>').join('');
  // top 5
  const por = {}; vs.forEach(r => { const o = por[r.cod] = por[r.cod] || {u:0,f:0,s:0}; o.u += r.q; o.f += r.v; o.s += r.s; });
  const lista = Object.entries(por).sort((a,b)=>b[1][modo]-a[1][modo]).slice(0,5), m2 = Math.max(...lista.map(x=>x[1][modo]), 1);
  const fmt = x => modo==='u' ? x.toLocaleString('pt-BR')+' un.' : brl(x);
  document.getElementById('top').innerHTML = lista.map(([c,o]) => '<div class="linha nome"><span class="rot">'+nomes[c]+'</span><span class="val">'+fmt(o[modo])+'</span></div>'+barra(Math.max(o[modo],0)/m2,'l')).join('');
  // origem
  const org = {}; let tot = 0;
  vs.filter(r => r.canal !== 'Não registrado').forEach(r => { org[r.canal] = (org[r.canal]||0)+r.v; tot += r.v; });
  const cs = Object.entries(org).sort((a,b)=>b[1]-a[1]);
  document.getElementById('origem').innerHTML = cs.length ? cs.map(([c,v]) => '<div class="linha nome"><span class="rot">'+c+'</span><span class="val">'+pct(v/tot,0)+' · '+brl(v)+'</span></div>'+barra(v/tot,'l')).join('') : '<p class="pergunta">Neste período a origem das vendas ainda não era anotada.</p>';
}
function fixos(){
  document.getElementById('margem').innerHTML = D.produtos.map(p => {
    const m = p[4], ok = p[5] === 'NA META';
    return '<div class="linha nome"><span class="rot">'+p[1]+'</span><span class="val '+(ok?'ok':'ruim')+'">'+pct(m)+'</span></div>'+barra(Math.max(m,0)/0.5, ok?'':'l');
  }).join('');
  const m = D.mei.find(x => x.ano === 2026) || D.mei.find(x => x[0] === 2026) || D.mei[D.mei.length-1];
  const [ano, acum, lim, pl, proj, pp, faixa, cons] = m;
  const cor = {VERDE:'#2E7D4F',AMARELO:'#B7791F',LARANJA:'#D9661F',VERMELHO:'#B3402A','VERMELHO ESCURO':'#7A1F12'}[faixa];
  document.getElementById('mei').innerHTML =
    '<div class="linha nome"><span>Vendido em '+ano+'</span><span class="val">'+brl(acum)+'</span></div>'+
    '<div class="mei-barra"><i style="left:'+Math.min(98,pl*100)+'%"></i></div>'+
    '<div class="linha nome"><span>Limite do ano</span><span class="val">'+brl(lim)+'</span></div>'+
    '<div class="linha nome"><span>Já usei</span><span class="val">'+pct(pl)+'</span></div>'+
    '<div class="linha nome"><span>Previsão para o ano</span><span class="val">'+brl(proj)+' ('+pct(pp)+')</span></div>'+
    '<p><span class="faixa" style="background:'+cor+'">'+faixa+'</span></p><p style="margin:0">'+cons+'</p>';
  document.getElementById('avisos').innerHTML =
    '<div class="alerta"><span>Notas fiscais pendentes (venda para empresa)</span><b class="'+(D.notas_pendentes?'ruim':'ok')+'">'+D.notas_pendentes+'</b></div>'+
    '<div class="alerta"><span>Materiais para repor</span><b class="'+(D.estoque_repor.length?'ruim':'ok')+'">'+(D.estoque_repor.length ? D.estoque_repor.join(', ') : 'nenhum')+'</b></div>';
}
sel.addEventListener('change', desenhar);
document.getElementById('abas').addEventListener('click', e => { if(e.target.dataset.k){ modo = e.target.dataset.k; document.querySelectorAll('#abas button').forEach(b => b.classList.toggle('on', b===e.target)); desenhar(); } });
fixos(); desenhar();
</script>
</body>
</html>
"""


def gerar_html(con, destino=HTML):
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    texto = MODELO.replace("__DADOS__", json.dumps(dados(con), ensure_ascii=False, separators=(",", ":")))
    destino.write_text(texto, encoding="utf-8")
    return destino


def gerar_png(html=HTML, png=PNG, largura=390, periodo="2026"):
    from playwright.sync_api import sync_playwright
    Path(png).parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page(viewport={"width": largura, "height": 800}, device_scale_factor=2)
        pag.goto(Path(html).resolve().as_uri())
        pag.select_option("#periodo", periodo)      # a imagem offline mostra o ano de 2026 (a lista de meses fica curta)
        pag.wait_for_timeout(300)
        pag.screenshot(path=str(png), full_page=True)
        nav.close()
    return png


def main():
    ap = argparse.ArgumentParser(description="Gera o painel para celular (HTML) a partir do banco.")
    ap.add_argument("--png", action="store_true", help="também gera a imagem estática (precisa do playwright)")
    a = ap.parse_args()
    con = criar_banco.conectar()
    print("HTML:", gerar_html(con))
    con.close()
    if a.png:
        print("Imagem:", gerar_png())


if __name__ == "__main__":
    main()
