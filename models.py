import database as db


class Usuario:
    def __init__(self, id_usuario, nome, email, perfil):
        self.id = id_usuario
        self.nome = nome
        self.email = email
        self.perfil = perfil


    @staticmethod
    def autenticar(email, senha):
        dados = db.autenticar_usuario(email,senha)
        if dados:
            id_u, nome, email, perfil = dados
            if perfil == 'admin': return Administrador(id_u, nome, email, perfil)
            elif perfil == 'professor': return Professor(id_u, nome, email, perfil)
            elif perfil == 'aluno': return Aluno(id_u, nome, email, perfil)
        return None

    @staticmethod
    def listar_usuarios():
        usuarios = db.listar_usuarios()
        return [Usuario(id, nome, email, perfil) for id, nome, email, perfil in usuarios]

    def atualizar_dados(id, nome, email):
        return db.alterar_NomeEmail(id, nome, email)


class Administrador(Usuario):

    @staticmethod
    def cadastrar_usuario(nome, email, senha, perfil):
        return db.cadastrar_usuario(nome, email, senha, perfil) #True se o cadastro for bem-sucedido, False caso contrário

    @staticmethod
    def listar_usuarios():
        usuarios = db.listar_usuarios()
        return [Administrador(id, nome, email, perfil) for id, nome, email, perfil in usuarios]

    
    @staticmethod
    def deletar_usuario( id_usuario):
        return db.deletar_usuario(id_usuario) #True se a exclusão for bem-sucedida, False caso contrário
    @staticmethod
    def atualizar_usuario( id_usuario, nome, email,senha, perfil):
        return db.atualizar_usuario(id_usuario, nome, email, senha, perfil) #True se a atualização for bem-sucedida, False caso contrário
    @staticmethod
    def encontrar_usuario_por_id( id_usuario):
        dados = db.encontrar_usuario_por_id(id_usuario)
        if dados:
            id_u, nome, email, perfil = dados
            if perfil == 'admin': return Administrador(id_u, nome, email, perfil)
            elif perfil == 'professor': return Professor(id_u, nome, email, perfil)
            elif perfil == 'aluno': return Aluno(id_u, nome, email, perfil)
        return None

class Professor(Usuario):
    @staticmethod
    def listar_professores():
        professores = db.listar_usuarios()
        return [Administrador(id_u, nome, email, perfil) for id_u, nome, email, perfil in professores if perfil in ('professor')]

class Aluno(Usuario):
    @staticmethod
    def listar_alunos():
        alunos = db.listar_usuarios()
        return [Administrador(id_u, nome, email, perfil) for id_u, nome, email, perfil in alunos if perfil in ('aluno')]


class Curso:
    def __init__(self, id_curso, nome, carga_horaria, professor_id):
        self.id = id_curso
        self.nome = nome
        self.carga_horaria = carga_horaria
        self.professor_id = professor_id


    @staticmethod
    def cadastrar_curso(nome, carga_horaria, professor_id, segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC):
        return db.cadastrar_curso(nome, carga_horaria, professor_id, segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC) #True se o cadastro for bem-sucedido, False caso contrário
    
    @staticmethod
    def listar_cursos():
        cursos = db.listar_cursos()
        return [Curso(id_c, nome, carga_horaria, professor_id) for id_c, nome, carga_horaria, professor_id in cursos]

    def listar_meuscursos():
        cursos = db.listar_meuscursos()
        return [Curso(id_c, nome, carga_horaria, professor_id) for id_c, nome, carga_horaria, professor_id in cursos]

    @staticmethod
    def deletar_curso(id_curso):
        return db.deletar_curso(id_curso) #True se a exclusão for bem-sucedida, False caso contrário

    def atualizar_curso(id_curso, nome, carga_horaria, professor_id):
        return db.atualizar_curso(id_curso, nome, carga_horaria, professor_id)



class Matricula:
    def __init__(self, id_m, aluno_id, curso_id, professorcurso_id,  Nota1, Nota2, Nota3, Nota4):
        self.id = id_m
        self.aluno_id = aluno_id #FK 
        self.curso_id = curso_id #FK
        self.professorcurso_id = professorcurso_id #FK
        self.Nota1 = Nota1
        self.Nota2 = Nota2
        self.Nota3 = Nota3
        self.Nota4 = Nota4

    @staticmethod
    def listar_matriculas():
        matriculas = db.listar_matriculas()
        return [Matricula(id_m, aluno_id, curso_id, professorcurso_id, Nota1, Nota2, Nota3, Nota4) for id_m, aluno_id, curso_id, professorcurso_id, Nota1, Nota2, Nota3, Nota4 in matriculas]
    
    def matricular_aluno(aluno_id, curso_id):
        Erro = None
        aluno_valido = db.encontrar_usuario_por_id(aluno_id)
        curso_valido = db.encontrar_curso_por_id(curso_id)
        if aluno_valido and curso_valido:
            return db.matricular_aluno(aluno_id, curso_id)
        else: 
            Erro = "Aluno ou curso não encontrado"
            return Erro

    def atualizar_notas(matricula_id, Nota1, Nota2, Nota3, Nota4):
        return db.atualizar_notas(matricula_id, Nota1, Nota2, Nota3, Nota4)

    @staticmethod
    def deletar_matricula(id_matricula, aluno_id, curso_id):
        return db.deletar_matricula(id_matricula, aluno_id, curso_id) #True se a exclusão for bem-sucedida, False caso contrário
