import json
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Sector
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def sector_create_list_view(request):
    if request.method == "GET":
        sectors = Sector.objects.all()
        data = [
            {"id": sector.id, "name": sector.name}
            for sector in sectors
        ]

        return JsonResponse(data, safe=False)

    elif request.method == "POST":
        data = json.loads(request.body.decode('utf-8'))
        new_sector = Sector(name=data['name'])
        new_sector.save()
        return JsonResponse(
            {'id': new_sector.id, 'name': new_sector.name},
            status=201
        )


@csrf_exempt
def sector_detail_update_view(request, pk):
    # Captura os dados do pk informado, se não encontrado retorna status 404
    sector = get_object_or_404(Sector, pk=pk)

    # GET para retornar os dados do pk (detail)
    if request.method == "GET":
        data = {
            "id": sector.id, 
            "name": sector.name
        }
        return JsonResponse(data)
    
    # PUT para alterar os dados (update)
    elif request.method == "PUT":
        data = json.loads(request.body.decode('utf-8'))
        sector.name = data["name"]
        sector.save()
        return JsonResponse(
            {'id': sector.id, 'name': sector.name}
        )

    # DELETE para deletar dados do pk
    elif request.method == "DELETE":
        sector.delete()
        return JsonResponse(
            {"message": "Setor excluído com sucesso!"},
            status=200 # Retorna status code 200 para receber a mensagem no corpo da requisição JSON
        )