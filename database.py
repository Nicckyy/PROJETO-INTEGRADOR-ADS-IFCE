import sqlite3
from sqlite3 import Error
import functools


def conectar():
    try:
        return sqlite3.connect("teste.db") 
    except Error as e:
        print(e)
        return None
    
################TABELA USUÁRIO
def criar_tabela_usuarios():
    
    conn = conectar()

    if conn is None:
        return

    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL,
                perfil TEXT NOT NULL
            )
        """)

        conn.commit()
        print("Tabela de usuários criada com sucesso!")

    except Error as erro:
        print("Erro ao criar tabela:", erro)

    finally:
        conn.close()

def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, email, perfil FROM usuarios")
    usuarios = cursor.fetchall()
    conn.close()
    return usuarios  # Retorna a lista de usuários

### acesso aos dados do banco de dados
def autenticar_usuario(email,senha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, email, perfil FROM usuarios WHERE email = ? and senha=?", (email,senha))
    dados = cursor.fetchone()
    conn.close()
    return dados # retorna dados se o usuário for encontrado, caso contrário retorna None

def encontrar_usuario_por_id(id_usuario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, email, perfil FROM usuarios WHERE id = ?", (id_usuario,))
    dados = cursor.fetchone()
    conn.close()
    return dados

def cadastrar_usuario(nome, email, senha, perfil):
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nome, email, senha, perfil) VALUES (?, ?, ?, ?)", (nome, email, senha, perfil))
        conn.commit()
        

        if perfil == "aluno":
            try:
                cursor.execute("SELECT MAX(id) FROM usuarios")
                ALUNOIDHorarioALO = cursor.fetchone()

                Aluno_IDHora = functools.reduce(lambda sub, ele: sub * 10 + ele, ALUNOIDHorarioALO)


                cursor.execute("INSERT INTO horarios (aluno_id) VALUES (?)", (Aluno_IDHora,)) ## se a virgula n tiver ali ele n funciona, tem uma diferença VITAL entre (Aluno_IDHora,) e (Aluno_IDHoras)
                conn.commit()
    
            except Error as erro:
                print("Erro ao cadastrar HORARIOS do usuario novo:", erro)
                return False
            finally:
                conn.close()
        return True
    except Exception:
        return False
    finally:
        conn.close()


def deletar_usuario(id_usuario): 
    try:
        conn = conectar()
        cursor = conn.cursor() 
        try:
            cursor.execute("DELETE FROM matriculas WHERE aluno_id = ?", (id_usuario,))
        except:
            pass
        cursor.execute("DELETE FROM usuarios WHERE id = ?", (id_usuario,))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def atualizar_usuario(id_usuario, nome, email, senha, perfil):
    conn = conectar()
    cursor = conn.cursor()
    if senha=="":
        try:
            cursor.execute("UPDATE usuarios SET nome = ?, email = ?, perfil = ? WHERE id = ?", (nome, email, perfil, id_usuario))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()
    else:
        try:
            cursor.execute("UPDATE usuarios SET nome = ?, email = ?, senha = ?, perfil = ? WHERE id = ?", (nome, email, senha, perfil, id_usuario))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

def alterar_NomeEmail(id_usuario, nome, email):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE usuarios SET nome = ?, email = ? WHERE id = ?", (nome, email, id_usuario))
        conn.commit()
        print('the fuck????????')
        return True
    except Exception:
        print('Falha ao atualizar dados')
        return False
    finally:
        conn.close()




#################################################################################TABELA CURSOS
def criar_tabela_cursos():
    conn = conectar()
    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cursos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                carga_horaria INTEGER NOT NULL,
                professor_id INTEGER NOT NULL,

                FOREIGN KEY (professor_id)
                REFERENCES usuarios(id)

            )
        """)

        conn.commit()
        print("Tabela cursos criada com sucesso!")

    except Error as erro:
        print("Erro ao criar cursos:", erro)

    finally:
        conn.close()

def listar_cursos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, carga_horaria, professor_id FROM cursos")
    cursos = cursor.fetchall()
    conn.close()
    return cursos

def listar_meuscursos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, carga_horaria, professor_id FROM cursos")
    cursos = cursor.fetchall()
    conn.close()
    return cursos

def cadastrar_curso(nome, carga_horaria, professor_id, segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC):
    conn = conectar()
    try:
        cursor = conn.cursor()
        # Verifica se o professor existe e possui o perfil correto
        cursor.execute("""
            SELECT id FROM usuarios
            WHERE id = ? AND perfil = ?
        """, (professor_id, "professor"))

        professor = cursor.fetchone()

        if professor is None:
            print("Professor não encontrado!")
            return False

        # Insere o curso no banco de dados
        cursor.execute("""
            INSERT INTO cursos (nome, carga_horaria, professor_id)
            VALUES (?, ?, ?)
        """, (nome, carga_horaria, professor_id))
        conn.commit()

        try:
            cursor.execute("SELECT MAX(id) FROM cursos")
            CursoIDHorarioALO = cursor.fetchone()
            Curso_IDHora = functools.reduce(lambda sub, ele: sub * 10 + ele, CursoIDHorarioALO)

            print (Curso_IDHora)
            print (segAB)
            print (segDC)
            print (terAB)
            print (terDC)

            cursor.execute("""
            INSERT INTO horarios (curso_id, segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC) VALUES (? ,?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (Curso_IDHora, segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC))
            conn.commit()


        except Error as erro:
            print("Erro ao cadastrar HORARIOS:", erro)
            return False
        finally:
            conn.close()

        print("Curso cadastrado com sucesso!")
        return True

    except Error as erro:
        print("Erro ao cadastrar curso:", erro)
        return False
    finally:
        conn.close()

def deletar_curso(id_curso):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM matriculas WHERE curso_id = ?", (id_curso,))
    except:
        pass    
    cursor.execute("DELETE FROM cursos WHERE id = ?", (id_curso,))
    conn.commit()
    conn.close() 

def atualizar_curso(id_curso, nome, carga_horaria, professor_id):
    conn = conectar()
    cursor = conn.cursor()
    # Verifica se o professor existe e possui o perfil correto
    cursor.execute("""
            SELECT id FROM usuarios
            WHERE id = ? AND perfil = ?
        """, (professor_id, "professor"))
    professor = cursor.fetchone()

    if professor is None:
        print("Professor não encontrado!")
        return False
    
    cursor.execute("""UPDATE cursos SET nome = ?, carga_horaria = ?, professor_id = ? WHERE id = ? """, (nome, carga_horaria, professor_id, id_curso))
    conn.commit()
    conn.close()
    return True

def encontrar_curso_por_id(id_curso):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM cursos WHERE id = ?", (id_curso,))
    dados = cursor.fetchone()
    conn.close()
    return dados
        


##############################################################################################TABELA HORÁRIO
def criar_tabela_horarios():
    # Estabelece a conexão com o banco
    conn = conectar()


    try:
        # Cria o cursor para executar comandos SQL
        cursor = conn.cursor()

        # Cria a tabela de horários
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS horarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                curso_id INTEGER,
                aluno_id INTEGER,

                segAB INTEGER,
                segDC INTEGER,
                terAB INTEGER,
                terDC INTEGER,
                quaAB INTEGER,
                quaDC INTEGER,
                quiAB INTEGER,
                quiDC INTEGER,
                sexAB INTEGER,
                sexDC INTEGER,

                FOREIGN KEY (curso_id)
                REFERENCES cursos(id)

                FOREIGN KEY (aluno_id)
                REFERENCES usuarios(id)
            )
        """)

        # Salva as alterações no banco
        conn.commit()

        print("Tabela horarios criada com sucesso!")

    except Error as erro:

        print("Erro ao criar tabela horarios:", erro)

    finally:
        # Fecha a conexão com o banco
        conn.close()

#########################################################################################TABELA MATRICULA
def criar_tabela_matriculas():
    conn = conectar()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS matriculas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                aluno_id INTEGER NOT NULL,
                curso_id INTEGER NOT NULL,
                

                professorcurso_id INTEGER NOT NULL,

                n1 REAL CHECK (n1 BETWEEN 0 AND 10),
                n2 REAL CHECK (n2 BETWEEN 0 AND 10),
                n3 REAL CHECK (n3 BETWEEN 0 AND 10),
                n4 REAL CHECK (n4 BETWEEN 0 AND 10),



                UNIQUE (aluno_id, curso_id),    

                FOREIGN KEY (aluno_id)
                REFERENCES usuarios(id),

                FOREIGN KEY (curso_id)
                REFERENCES cursos(id),

                FOREIGN KEY (professorcurso_id)
                REFERENCES cursos(professor_id)

                
            )
        """)
        conn.commit()
        print("Tabela matriculas criada com sucesso!")

    except Error as erro:
        print("Erro ao criar matriculas:", erro)

    finally:
        conn.close()

def listar_matriculas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, aluno_id, curso_id, professorcurso_id , N1, N2, N3, N4 FROM matriculas ORDER BY aluno_id ASC")
    matriculas = cursor.fetchall()
    conn.close()
    return matriculas

def matricular_aluno(id_usuario, id_curso):
        try:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("SELECT professor_id FROM cursos WHERE id = ?", (id_curso))
            professor = cursor.fetchone()
            #o rolê q foi pra descobrir isso aq foi desnecessário, nem é complicado eu so tava faltando a informação que "fetchall" exporta informação como "tuple", já faz uns 6 dias q eu n faço nada nesse computador
            #além de programar, eu tô sofrendo as consequencias de me jogar de cabeça em uma metodologia de codigo do qual eu n sabia nada.

            professorINT = int(''.join(map(str, professor)))


            cursor.execute("SELECT segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC FROM horarios WHERE curso_id = ? ", (id_curso))
            C_HoraT = cursor.fetchone()
            cursor.execute("SELECT segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC FROM horarios WHERE aluno_id = ? ", (id_usuario))
            A_HoraT = cursor.fetchone()
            print (C_HoraT)
            print (A_HoraT)
            

            Aluno_Horarios = list(A_HoraT)
            Curso_Horarios = list(C_HoraT)
            loop = 0

            for rows in Aluno_Horarios:
                if Aluno_Horarios[loop] == None:
                    Aluno_Horarios[loop] = 0
                if Curso_Horarios[loop] == None:
                    Curso_Horarios[loop] = 0 
                loop += 1
            
            ##Verifica todas as partes das tuple ali em cima pra verificar se as 2 não são 1(True)
            CheckHorarios = all(a == 0 or b == 0 for a, b in zip(Curso_Horarios, Aluno_Horarios)) 
            if CheckHorarios == True:
                loop = 0
                for rows in Aluno_Horarios:
                    if Aluno_Horarios[loop] == 1:
                        pass
                    else: 
                        Aluno_Horarios[loop] = Curso_Horarios[loop]
                    print (Aluno_Horarios[loop])    
                    loop += 1


                cursor.execute("INSERT OR IGNORE INTO matriculas (aluno_id, curso_id, professorcurso_id, N1, N2, N3, N4) VALUES (?, ?, ?, 0 , 0 , 0 , 0)", (id_usuario, id_curso, professorINT))
                cursor.execute("""UPDATE horarios SET segAB =?, segDC =?, terAB =?, terDC =?, quaAB =?, quaDC =?, quiAB =?, quiDC =?, sexAB =?, sexDC =? WHERE aluno_id = ?""", 
                
                (Aluno_Horarios[0], Aluno_Horarios[1], Aluno_Horarios[2], Aluno_Horarios[3], Aluno_Horarios[4], Aluno_Horarios[5], Aluno_Horarios[6], Aluno_Horarios[7], Aluno_Horarios[8], Aluno_Horarios[9], id_usuario)) 


                conn.commit()

                return True
            else:
                return 'Check de horarios falhou'
        except:
            return 'Falha na matricula'
            
        finally:
            conn.close()


def deletar_matricula(id_matricula, id_usuario, id_curso): 
    try:
        conn = conectar()
        cursor = conn.cursor() 

        cursor.execute("SELECT segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC FROM horarios WHERE curso_id = ? ", (id_curso))
        C_HoraT = cursor.fetchone()
        cursor.execute("SELECT segAB, segDC, terAB, terDC, quaAB, quaDC, quiAB, quiDC, sexAB, sexDC FROM horarios WHERE aluno_id = ? ", (id_usuario))
        A_HoraT = cursor.fetchone()

        Aluno_Horarios = list(A_HoraT) + [5] 
        Curso_Horarios = list(C_HoraT) + [5]
                
        loop = 0
        for rows in Aluno_Horarios:            
            if Aluno_Horarios[loop] == None:
                Aluno_Horarios[loop] = 0
            if Curso_Horarios[loop] == None:
                Curso_Horarios[loop] = 0    
            loop += 1
        
        loop = 0             
        for rows in Aluno_Horarios:
            if Aluno_Horarios[loop] + Curso_Horarios[loop] == 2:
                Aluno_Horarios[loop] = 0
            else: 
                pass   
            loop += 1
                
        print (Aluno_Horarios)
        print (Curso_Horarios)
        cursor.execute("""UPDATE horarios SET segAB =?, segDC =?, terAB =?, terDC =?, quaAB =?, quaDC =?, quiAB =?, quiDC =?, sexAB =?, sexDC =? WHERE aluno_id = ?""", 
        (Aluno_Horarios[0], Aluno_Horarios[1], Aluno_Horarios[2], Aluno_Horarios[3], Aluno_Horarios[4], Aluno_Horarios[5], Aluno_Horarios[6], Aluno_Horarios[7], Aluno_Horarios[8], Aluno_Horarios[9], id_usuario,)) 
        
        cursor.execute("DELETE FROM matriculas WHERE id = ?", (id_matricula,))  ## se a virgula n tiver ali ele n funciona, tem uma diferença VITAL entre (Aluno_IDHora,) e (Aluno_IDHoras)
        conn.commit()
        conn.close()
        return True
    

    except:
        print("Falha ao deletar matricula")
        return False
    finally:
        conn.close()
        
def atualizar_notas(matricula_id, Nota1, Nota2, Nota3, Nota4):
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id FROM matriculas
            WHERE id = ?
        """, (matricula_id))
        matricula = cursor.fetchone()

        if matricula is None:
            print("Professor não encontrado!")
            return False

        cursor.execute("UPDATE matriculas SET n1 = ?, n2 = ?, n3 = ?, n4 = ? WHERE id =?", (Nota1, Nota2, Nota3, Nota4, matricula_id))

        conn.commit()
        print ("bruh")
        return True
    except:
        print ("FUCK")
        return False
    finally:
        conn.close



####################################################################################################


### dados iniciais do banco de dados
def preencher_dados_iniciais():
    
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO usuarios (id, nome, email, senha, perfil) VALUES (1, 'Admin', 'admin@admin.com', 'admin', 'admin')")

        conn.commit()
    except Error as e:
        print(e)                 
    finally:
        if conn:
            conn.close()