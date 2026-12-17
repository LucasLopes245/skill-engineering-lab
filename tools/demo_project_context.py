#!/usr/bin/env python3
"""Cenário reproduzível de oito etapas, com e sem Git; sem chamadas de IA."""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import uuid

LAB = Path(__file__).resolve().parents[1]
SKILL = LAB / 'skills/universal/project-context'
SCRIPT = SKILL / 'scripts/context.py'
FIXTURE = LAB / 'evaluations/fixtures/project-context-demo'


def write(root, name, content):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8', newline='\n')


def make_fixture():
    if FIXTURE.exists():
        return
    write(FIXTURE, 'README.md', '# Central de pedidos\nProjeto sintético: pedidos, aprovações e integrações.\nPython, JSON, YAML e SQL. Sem serviços externos ou dados reais.\n')
    write(FIXTURE, '.gitignore', '.project-context/\n__pycache__/\nwork/\n')
    write(FIXTURE, 'src/rules.py', 'MAX_ITEMS = 10\n')
    write(FIXTURE, 'src/orders.py', 'def create_order(items):\n    if not items:\n        raise ValueError("empty order")\n    return {"items": list(items), "status": "open"}\n')
    write(FIXTURE, 'src/health.py', 'def health():\n    return {"status": "ok"}\n')
    write(FIXTURE, 'tests/test_orders.py', 'from src.orders import create_order\n\ndef test_create():\n    assert create_order(["item"])["status"] == "open"\n')
    write(FIXTURE, 'flows/intake.json', json.dumps({'name': 'intake', 'trigger': 'manual', 'steps': ['validate', 'approve', 'create-order'], 'environment': 'synthetic'}, indent=2))
    write(FIXTURE, 'apps/orders.pa.yaml', 'Screen: Orders\nControls:\n  - Name: CreateButton\n    Action: CreateOrder\n')
    write(FIXTURE, 'agents/helpdesk.yaml', 'name: helpdesk\ntopics:\n  - order-status\ntools:\n  - get-order\n')
    write(FIXTURE, 'data/schema.sql', 'CREATE TABLE orders (id INTEGER PRIMARY KEY, status TEXT NOT NULL);\n')
    write(FIXTURE, 'integrations/openapi.json', json.dumps({'openapi': '3.0.0', 'info': {'title': 'Synthetic Orders', 'version': '1.0.0'}, 'paths': {'/orders': {'get': {'summary': 'List orders'}}}}, indent=2))
    write(FIXTURE, 'docs/architecture.md', '# Arquitetura\nNúcleo Python separado de contratos e exemplos de plataforma.\nOs arquivos de plataforma são ilustrações, não exports válidos para importação.\n')
    write(FIXTURE, 'docs/decisions.md', '# Decisões\nSem banco em execução para permitir teste local isolado. SQL é contrato ilustrativo.\n')
    write(FIXTURE, 'docs/status.md', '# Estado\nCriação de pedidos concluída. Cancelamento pendente.\n')
    write(FIXTURE, 'docs/issues.md', '# Limitações\nSem autenticação, persistência ou conectores reais. Limite MAX_ITEMS documentado, ainda não aplicado no create_order.\n')
    # Independent operational topics make selective retrieval measurable without
    # claiming that a capable agent would need to read all of them on every task.
    topics = ['estoque', 'entrega', 'cobranca', 'devolucao', 'catalogo', 'auditoria',
              'notificacoes', 'relatorios', 'conciliacao', 'suporte', 'retencao', 'importacao']
    for i, topic in enumerate(topics):
        write(FIXTURE, f'docs/operations/{topic}.md', f'''# Procedimento sintético: {topic}

## Escopo
Este documento descreve o contrato planejado do componente {topic}. O componente
não está implementado no exemplo. Sua presença permite testar que uma consulta
sobre pedidos não carrega documentação operacional independente.

## Entrada e validação
A solicitação precisa de identificador lógico, data de criação e referência ao
pedido. Rejeitar identificador ausente. Nunca incluir conteúdo pessoal no log.
Deduplicar pelo identificador antes de registrar um novo processamento.

## Processamento
Receber a solicitação, validar os campos e registrar estado recebido. Uma falha
transitória pode ser repetida até {i % 3 + 2} vezes; após isso, marcar pendente de
revisão. O contrato externo ainda deve ser definido antes de uma implementação.

## Saída e observabilidade
Emitir resultado com id lógico, estado e código do motivo. Não retornar detalhes
internos de uma exceção ao consumidor. Medir contagem de falhas e duração por
tipo de operação, preservando a distinção entre falha técnica e regra de negócio.

## Critérios de aceitação
- Entrada repetida não duplica o processamento.
- Entrada inválida permanece identificável sem dados sensíveis.
- Falha transitória termina após o limite previsto.
- Alteração deste contrato não muda o limite MAX_ITEMS de pedidos.

## Pendências
Confirmar proprietário, armazenamento, integração e critérios de retry antes
de implementar. Nenhum desses fatos representa um sistema de produção.
''')


CONFIG = {'schema': 1, 'exclude': ['work/*'], 'modules': {
    'pedidos': {'level': 2, 'keywords': ['pedidos', 'limite', 'cancelamento'], 'sources': ['src/*', 'tests/*'], 'depends_on': []},
    'arquitetura': {'level': 2, 'keywords': ['arquitetura', 'estrutura'], 'sources': ['README.md', '.gitignore', 'docs/architecture.md'], 'depends_on': []},
    'integracoes': {'level': 3, 'keywords': ['fluxo', 'app', 'agente', 'sql', 'api'], 'sources': ['flows/*', 'apps/*', 'agents/*', 'data/*', 'integrations/*'], 'depends_on': []},
    'operacoes': {'level': 3, 'keywords': ['estoque', 'entrega', 'operação'], 'sources': ['docs/operations/*'], 'depends_on': []},
    'decisoes': {'level': 2, 'keywords': ['decisão'], 'sources': ['docs/decisions.md'], 'depends_on': []},
    'estado': {'level': 2, 'keywords': ['estado', 'pendente'], 'sources': ['docs/status.md', 'docs/issues.md'], 'depends_on': ['pedidos']}}}


def scenario(base, use_git):
    root = base / ('with-git' if use_git else 'without-git')
    shutil.copytree(FIXTURE, root)
    env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(base.resolve()), PYTHONDONTWRITEBYTECODE='1')
    def git(*args):
        subprocess.run(['git', '-C', str(root), *args], check=True, capture_output=True, env=env)
    if use_git:
        git('init', '-b', 'main')
        git('add', '.')
        git('-c', 'user.name=Skill Lab Test', '-c', 'user.email=test@example.invalid', 'commit', '-m', 'Synthetic initial project')
    def call(mode, *args, code=0):
        r = subprocess.run([sys.executable, str(SCRIPT), mode, '--project', str(root), *args],
                           capture_output=True, text=True, encoding='utf-8', env=env)
        if r.returncode != code:
            raise RuntimeError(r.stdout + r.stderr)
        return json.loads(r.stdout), r.stdout
    write(root, 'work/config.json', json.dumps(CONFIG))
    call('initialize', '--config', str(root / 'work/config.json'))
    summary = '# Central de pedidos\nObjetivo: testar continuidade local. Criação pronta; cancelamento pendente.\nÍndice: pedidos/arquitetura/decisoes/estado (nível 2), integracoes/operacoes (nível 3).\nSem produção ou serviços conectados. Verificado em 2026-12-17.\n'
    evidence = {'pedidos': ['src/orders.py', 'src/rules.py', 'tests/test_orders.py'],
                'arquitetura': ['README.md', 'docs/architecture.md'],
                'integracoes': ['flows/intake.json', 'apps/orders.pa.yaml', 'agents/helpdesk.yaml', 'data/schema.sql', 'integrations/openapi.json'],
                'operacoes': ['docs/operations/estoque.md'], 'decisoes': ['docs/decisions.md'],
                'estado': ['docs/status.md', 'docs/issues.md']}
    bodies = {
        'pedidos': '# Pedidos\nConfirmado: create_order rejeita lista vazia e cria estado open. MAX_ITEMS = 10 em src/rules.py, constante ainda não aplicada na criação. Teste em tests/test_orders.py. Convenção: funções Python pequenas, snake_case. Verificado em 2026-12-17.\nPendente: cancelamento e aplicação do limite.\n',
        'arquitetura': '# Arquitetura\nREADME.md e docs/architecture.md: núcleo Python, contratos JSON/YAML/SQL e documentos separados. Não há dependências externas de runtime. Verificado em 2026-12-17.\n',
        'integracoes': '# Integrações\nflows/intake.json ilustra validate/approve/create-order. apps/orders.pa.yaml ilustra criação; agents/helpdesk.yaml ilustra consulta. data/schema.sql define orders. integrations/openapi.json descreve GET /orders. Não são exports homologados nem conexões reais. Verificado em 2026-12-17.\n',
        'operacoes': '# Operações\nDocumentos em docs/operations descrevem contratos planejados e não implementados, incluindo estoque, entrega e cobrança. São independentes do limite de pedidos. Fonte: docs/operations/estoque.md; verificado em 2026-12-17.\n',
        'decisoes': '# Decisões\nSem banco em execução para manter isolamento dos testes; SQL é contrato ilustrativo. Fonte: docs/decisions.md, verificado em 2026-12-17.\n',
        'estado': '# Estado\nCriação concluída; cancelamento pendente. Sem autenticação/persistência. MAX_ITEMS não aplicado. Fontes: docs/status.md, docs/issues.md; verificado em 2026-12-17.\n'}
    def update(names, current_summary):
        report, _ = call('resume', '--strict')
        payload = {'revision': report['revision'], 'scan_token': report['scan_token'], 'summary': current_summary,
                   'modules': {n: {'content': bodies[n], 'evidence': evidence[n]} for n in names}}
        write(root, '.project-context/pending-update.json', json.dumps(payload))
        call('update', '--input', str(root / '.project-context/pending-update.json'))
        (root / '.project-context/pending-update.json').unlink()
    update(list(bodies), summary)
    call('validate')
    # End of simulated session 1: no Python process or in-memory model state shared.
    resumed, resume_text = call('resume', '--task', 'consultar limite de pedidos')
    assert resumed['valid'] and resumed['selected_modules'] == ['pedidos']
    selected_text = (root / resumed['read_next'][0]).read_text(encoding='utf-8')
    assert 'MAX_ITEMS = 10' in selected_text
    queried, _ = call('query', '--modules', 'pedidos')
    assert queried['valid']
    full_files = [p for p in FIXTURE.rglob('*') if p.is_file()]
    full_bytes = sum(len(p.read_bytes()) for p in full_files)
    skill_text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    selective_chars = len(skill_text) + len(resume_text) + len(selected_text)
    full_chars = sum(len(p.read_text(encoding='utf-8')) for p in full_files)
    # Implement and test a real small feature in the isolated demo copy.
    code = (root / 'src/orders.py').read_text(encoding='utf-8')
    code += '\ndef cancel_order(order):\n    if order["status"] != "open":\n        raise ValueError("only open orders can be cancelled")\n    return {**order, "status": "cancelled"}\n'
    write(root, 'src/orders.py', code)
    scope = {}
    exec(compile(code, 'synthetic-orders.py', 'exec'), scope)
    assert scope['cancel_order'](scope['create_order'](['item']))['status'] == 'cancelled'
    try:
        scope['cancel_order']({'status': 'cancelled'})
        raise AssertionError('Repeated cancellation should fail')
    except ValueError:
        pass
    write(root, 'docs/status.md', '# Estado\nCriação e cancelamento concluídos. Aplicação do limite pendente.\n')
    before = {n: (root / f'.project-context/modules/{n}.md').read_bytes() for n in bodies}
    bodies['pedidos'] = bodies['pedidos'].replace('Pendente: cancelamento e aplicação do limite.',
        'cancel_order cancela pedidos open e rejeita estados diferentes; teste executado no cenário. Pendente: aplicação do limite.')
    bodies['estado'] = bodies['estado'].replace('Criação concluída; cancelamento pendente.', 'Criação e cancelamento concluídos.')
    summary = summary.replace('Criação pronta; cancelamento pendente.', 'Criação e cancelamento prontos; aplicação do limite pendente.')
    update(['pedidos', 'estado'], summary)
    call('validate')
    after = {n: (root / f'.project-context/modules/{n}.md').read_bytes() for n in bodies}
    rewritten = [n for n in bodies if before[n] != after[n]]
    assert sorted(rewritten) == ['estado', 'pedidos']
    resumed2, _ = call('resume', '--task', 'cancelamento pedidos')
    assert resumed2['valid']
    write(root, 'src/rules.py', 'MAX_ITEMS = 20\n')
    drift, _ = call('validate', code=2)
    assert 'pedidos' in drift['stale_modules'] and drift['summary_stale']
    # Repair the deliberate stale information after recording detection.
    bodies['pedidos'] = bodies['pedidos'].replace('MAX_ITEMS = 10', 'MAX_ITEMS = 20')
    update(['pedidos', 'estado'], summary)
    assert call('validate')[0]['valid']
    return {'backend': resumed['metrics']['backend'],
            'steps': ['initialize-confirmed', 'session-1-process-ended', 'new-process-resume', 'query-limit-10',
                      'implement-and-test-cancel', 'incremental-update-two-modules', 'new-process-resume', 'detect-stale-limit-20'],
            'full_analysis': {'source_files_loaded': len(full_files), 'bytes': full_bytes,
                              'estimated_tokens_chars_div_4': math.ceil(full_chars / 4)},
            'selective_resume': {'context_files_loaded': 3, 'includes': ['SKILL.md', 'resume JSON (includes SUMMARY.md)', 'modules/pedidos.md'],
                                 'source_files_loaded_by_model': 0, 'estimated_tokens_chars_div_4': math.ceil(selective_chars / 4),
                                 'helper_source_files_hashed': resumed['metrics']['source_files_hashed'],
                                 'helper_source_bytes_hashed': resumed['metrics']['source_bytes_hashed'],
                                 'helper_context_files_read': len(CONFIG['modules']) + 3},
            'estimated_context_reduction_percent': round((1 - selective_chars / full_chars) * 100, 1),
            'modules_rewritten_for_feature': rewritten, 'stale_detected': sorted(drift['stale_modules']),
            'feature_assertions_passed': 2, 'final_context_valid': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', default='evaluations/results/project-context-metrics.json')
    args = parser.parse_args()
    make_fixture()
    base = LAB / 'work' / ('demo-' + uuid.uuid4().hex[:8])
    base.mkdir(parents=True)
    results = {'method': 'Processos novos simulam sessões; sem chamadas de modelo, medição de créditos ou tokenizer real. Baseline é leitura exaustiva dos arquivos elegíveis; não compara com busca seletiva nativa do agente.',
               'git': scenario(base, True), 'without_git': scenario(base, False)}
    write(LAB, args.report, json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(results, ensure_ascii=True, indent=2))
    print('Projetos de teste preservados em: ' + str(base))


if __name__ == '__main__':
    main()
