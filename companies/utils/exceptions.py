from rest_framework.exceptions import APIException


class NotFoundEmployer(APIException):
    status_code = 404
    default_detail = 'Funcionário não encontrado.'
    default_code = 'not_found_employer'

class NotFoundGroup(APIException):
    status_code = 404
    default_detail = 'Grupo não encontrado.'
    default_code = 'not_found_group'

class RequiredFields(APIException):
    status_code = 400
    default_detail = 'Campos obrigatórios não foram enviados.'
    default_code = 'error_required_fields'

class NotFoundTaskStatus(APIException):
    status_code = 404
    default_detail = 'Status da tarefa não encontrado.'
    default_code = 'not_found_task_status'

class NotFoundTask(APIException):
    status_code = 404
    default_detail = 'Tarefa não encontrada.'
    default_code = 'not_found_task'