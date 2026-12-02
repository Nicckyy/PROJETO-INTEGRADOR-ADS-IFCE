from flask import Flask, render_template, request, redirect, url_for, session

from database import *
from models import *

app = Flask(__name__)
app.secret_key = 'essa_eh_minha_chave_secreta_para_criar_sessoes_de_usuario' #
@app.route('/', methods=['GET', 'POST'])
def login():
    erro = None
    if request.method == 'POST':
        usuario = Usuario.autenticar(request.form.get('email'), request.form.get('senha'))
        if usuario:
            session['user_id'] = usuario.id
            session['user_nome'] = usuario.nome
            session['user_email'] = usuario.email
            session['user_perfil'] = usuario.perfil
            
            if usuario.perfil == 'admin': return redirect(url_for('painel_admin'))
            elif usuario.perfil == 'professor': return redirect(url_for('painel_professor'))
            elif usuario.perfil == 'aluno': return redirect(url_for('painel_aluno'))

        else:
            erro = "E-mail ou senha incorretos."
    return render_template('login.html', erro=erro)

@app.route('/admin', methods=['GET', 'POST'])
def painel_admin():
    if session.get('user_perfil') != 'admin': return redirect(url_for('login'))
    
    if request.method == 'POST':
        acao = request.form.get('acao')
        if acao == 'cadastrar_usuario':
            Administrador.cadastrar_usuario(request.form['nome'], request.form['email'], request.form['senha'], request.form['perfil'])
        
        elif acao == 'deletar_usuario':
            Administrador.deletar_usuario(request.form['id'])

        elif acao == 'atualizar_usuario':
            Administrador.atualizar_usuario(request.form['id'],request.form['nome'], request.form['email'], request.form['senha'], request.form['perfil'])

        elif acao == 'DeletarConta':
            Administrador.deletar_usuario(request.form['id'])
            session.clear()
            return redirect(url_for('login'))


    usuarios = Administrador.listar_usuarios()
    
    
    return render_template('admin/admin.html', usuarios=usuarios, nome=session.get('user_nome'), id = session.get('user_id'))

@app.route('/admin_cursos', methods=['GET', 'POST'])
def admin_cursos():
    if session.get('user_perfil') != 'admin': return redirect(url_for('login'))
    erro = None

    if request.method == 'POST':
        acao = request.form.get('acao')
        if acao == 'cadastrar_curso':
            if Curso.cadastrar_curso(request.form['nome'], request.form['carga_horaria'], request.form['professor_id'], request.form.get('segAB'), request.form.get('segDC'), request.form.get('terAB'), request.form.get('terDC') , request.form.get('quaAB') , request.form.get('quaDC') , request.form.get('quiAB') , request.form.get('quiDC') , request.form.get('sexAB') , request.form.get('sexDC')) == True:
                pass
            else:
                erro = "Erro ao cadastrar curso, professor não existente."
        elif acao == 'deletar_curso':
            Curso.deletar_curso(request.form['id'])

        elif acao == 'atualizar_curso':
            if Curso.atualizar_curso(request.form['id'], request.form['nome'], request.form['carga_horaria'], request.form.get('professor_id')) == True:
                pass
            else:
                erro = "Erro ao atualizar curso, professor ou curso não existente."


    alunos = Aluno.listar_alunos()
    cursos = Curso.listar_cursos()
    matriculados = Matricula.listar_matriculas()

    return render_template('admin/administrarcursos.html', cursos=cursos, matriculados= matriculados, alunos = alunos, nome=session.get('user_nome'), id = session.get('user_id'), erro = erro)



@app.route('/admin/admin_professores', methods=['GET', 'POST'])
def admin_professores():
    if session.get('user_perfil') != 'admin': return redirect(url_for('login'))
    
    if request.method == 'POST':    
        acao = request.form.get('acao')
        if acao == 'cadastrar_professor':
            Administrador.cadastrar_usuario(request.form['nome'], request.form['email'], request.form['senha'], request.form['perfil'])

        
        elif acao == 'deletar_professor':
            Administrador.deletar_usuario(request.form['id'])

        elif acao == 'atualizar_professor':
            Administrador.atualizar_usuario(request.form['id'],request.form['nome'], request.form['email'], request.form['senha'], request.form('perfil'))


    professores = Professor.listar_professores()

    return render_template('admin/administrarprofessores.html', professores = professores, nome=session.get('user_nome'), id = session.get('user_id'))

@app.route('/admin_alunos', methods=['GET', 'POST'])
def admin_alunos():
    if session.get('user_perfil') != 'admin': return redirect(url_for('login'))
    
    if request.method == 'POST':    
        acao = request.form.get('acao')
        if acao == 'cadastrar_aluno':
            Administrador.cadastrar_usuario(request.form['nome'], request.form['email'], request.form['senha'], request.form['perfil'])
        
        elif acao == 'deletar_aluno':
            Administrador.deletar_usuario(request.form['id'])

        elif acao == 'atualizar_aluno':
            Administrador.atualizar_usuario(request.form['id'],request.form['nome'], request.form['email'], request.form['senha'], request.form('perfil'))


    alunos = Aluno.listar_alunos()

    return render_template('admin/administraralunos.html', alunos = alunos, nome=session.get('user_nome'), id = session.get('user_id'))


@app.route('/admin_matriculas', methods=['GET', 'POST'])
def admin_matriculas():
    if session.get('user_perfil') != 'admin': return redirect(url_for('login'))
    erro = None



    if request.method == 'POST':
        acao = request.form.get('acao')

        if acao == 'matricular_aluno':
            if Matricula.matricular_aluno(request.form.get('aluno_id'), request.form.get('curso_id')) == True:
                pass
            else: 
                erro = "Erro ao matricular aluno, horarios incompatíveis ou professor/curso não existente."

        elif acao == 'deletar_matricula':
            Matricula.deletar_matricula(request.form.get('matricula_id'), request.form.get('aluno_id'), request.form.get('curso_id'))

    alunos = Aluno.listar_alunos()
    cursos = Curso.listar_cursos()
    matriculados = Matricula.listar_matriculas()

    return render_template('admin/administrarmatriculas.html', cursos=cursos, matriculados= matriculados, alunos = alunos, nome=session.get('user_nome'), id = session.get('user_id'), erro = erro)




###############################################

    
@app.route('/professor', methods=['GET', 'POST'])
def painel_professor():
    if session.get('user_perfil') != 'professor': return redirect(url_for('login'))

    if request.method == 'POST':
        acao = request.form.get('acao')


        if acao == 'DeletarConta':
            Administrador.deletar_usuario(request.form['id'])
            session.clear()
            return redirect(url_for('login'))

        elif acao == 'atualizar_Dados':
            Usuario.atualizar_dados(request.form['id'], (request.form['nome']), (request.form['email']))
            ##parte responsável por atualizar a sessão com os dados novos
            session["user_nome"] = request.form.get("nome")
            session["user_email"] = request.form.get("email")
        
    return render_template('professor/professor.html', nome=session.get('user_nome'), email=session.get('user_email'), id=session.get('user_id'), perfil = session.get('user_perfil'))

@app.route('/professorcursos', methods=['GET', 'POST'])
def professor_cursos():
    if session.get('user_perfil') != 'professor': return redirect(url_for('login'))

    cursos = Curso.listar_cursos()
    return render_template('professor/professorcursos.html', cursos=cursos, nome=session.get('user_nome'), email=session.get('user_email'), id=session.get('user_id'))

@app.route('/professormatriculas', methods=['GET', 'POST'])
def professor_matriculas():
    if session.get('user_perfil') != 'professor': return redirect(url_for('login'))

    erro = None
    if request.method == 'POST':
        acao = request.form.get('acao')
        if acao == 'atualizar_notas':
            if Matricula.atualizar_notas(request.form['id'], request.form.get('Nota1'), request.form.get('Nota2'), request.form.get('Nota3'), request.form.get('Nota4')) == True:
                pass
            else:
                erro = "Falha ao atualizar notas, matricula possivelmente inexistente."


    matriculados = Matricula.listar_matriculas()
    return render_template('professor/professormatriculas.html', matriculados = matriculados, nome=session.get('user_nome'), email=session.get('user_email'), id=session.get('user_id'), erro = erro)



@app.route('/aluno', methods=['GET', 'POST'])
def painel_aluno():
    if session.get('user_perfil') != 'aluno': return redirect(url_for('login'))

    if request.method == 'POST':
        acao = request.form.get('acao')
        if acao == 'atualizar_DadosAluno':
            Aluno.alterar_DadosAluno(request.form['id'], request.form.get('nome'), request.form.get('email'))


            ##parte responsável por atualizar a sessão com os dados novos
            session["user_nome"] = request.form.get("nome")
            session["user_email"] = request.form.get("email")

        elif acao == 'DeletarConta':
            Administrador.deletar_usuario(request.form['id'])
            session.clear()
            return redirect(url_for('login'))

        
    return render_template('aluno/aluno.html', nome=session.get('user_nome'), email=session.get('user_email'), id=session.get('user_id'))

@app.route('/aluno_cursos', methods=['GET', 'POST'])
def aluno_cursos():
    if session.get('user_perfil') != 'aluno': return redirect(url_for('login'))

    cursos = Curso.listar_cursos()

    return render_template('aluno/alunocursos.html', nome=session.get('user_nome'), email=session.get('user_email'), id=session.get('user_id'), cursos = cursos)

@app.route('/aluno_matriculas', methods=['GET', 'POST'])
def aluno_matriculas():
    if session.get('user_perfil') != 'aluno': return redirect(url_for('login'))

    matriculados = Matricula.listar_matriculas()

    return render_template('aluno/alunomatriculas.html', nome=session.get('user_nome'), email=session.get('user_email'), id=session.get('user_id'), matriculados = matriculados)

@app.route('/painel')
def painel():
    if session.get('user_perfil') == 'admin': return redirect(url_for('painel_admin'))
    elif session.get('user_perfil') == 'aluno': return redirect(url_for('painel_aluno'))
    elif session.get('user_perfil') == 'professor': return redirect(url_for('painel_professor'))


@app.route('/cursos')
def cursos():
    if session.get('user_perfil') == 'admin': return redirect(url_for('admin_cursos'))
    elif session.get('user_perfil') == 'professor': return redirect(url_for('professor_cursos'))
    elif session.get('user_perfil') == 'aluno': return redirect(url_for('aluno_cursos'))

@app.route('/professores')
def professores():
    if session.get('user_perfil') == 'admin': return redirect(url_for('admin_professores'))
    else: pass

@app.route('/alunos')
def alunos():
    if session.get('user_perfil') == 'admin': return redirect(url_for('admin_alunos'))
    else: pass

@app.route('/matriculas')
def matriculas():
    if session.get('user_perfil') == 'admin': return redirect(url_for('admin_matriculas'))
    elif session.get('user_perfil') == 'professor': return redirect(url_for('professor_matriculas'))
    elif session.get('user_perfil') == 'aluno': return redirect(url_for('aluno_matriculas'))


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))



if __name__ == '__main__':
    criar_tabela_usuarios()
    criar_tabela_cursos()
    criar_tabela_horarios()
    criar_tabela_matriculas()

    preencher_dados_iniciais()
    app.run(debug=True)


