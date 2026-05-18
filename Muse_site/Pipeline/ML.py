import torchvision.models as models
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image
import torch


device ='cuda' if torch.cuda.is_available() else 'cpu'

def extract_Style_mean(layer):
    return torch.mean(layer , dim =(2,3))

def extract_Style_std(layer):
    return torch.std(layer , dim = (2,3))

class style_encoder(torch.nn.Module):
    def __init__(self):
        super().__init__()
        vgg = models.vgg16(weights=models.VGG16_Weights.IMAGENET1K_V1)
        features = list(vgg.features.children())

        self.slice1 = torch.nn.Sequential(*features[:4])
        self.slice2 = torch.nn.Sequential(*features[4:9])
        self.slice3 = torch.nn.Sequential(*features[9:16])

        for params in self.parameters():
            params.requires_grad = False

        self.mlp = torch.nn.Sequential(
            torch.nn.Linear(896,500),
            torch.nn.ReLU(),
            torch.nn.Linear(500,128),
        )

    def forward(self,x):
        s1 = self.slice1(x)
        s2 = self.slice2(s1)
        s3 = self.slice3(s2)

        mu = torch.cat([extract_Style_mean(s1),
                       extract_Style_mean(s2),
                       extract_Style_mean(s3)],dim = 1)
        std = torch.cat([extract_Style_std(s1),
                       extract_Style_std(s2),
                       extract_Style_std(s3)],dim = 1)
        style = self.mlp(torch.cat([mu,std],dim =1 ))
        style = F.normalize(style)
        return mu,std,style

style_enc = style_encoder().to(device)

import torch

checkpoint = torch.load(r'C:/Users/Rhyth/Desktop/Django_projects/Muse/Muse/Muse_site/Pipeline/muse_model_epoch_49.pth')


state_dict = checkpoint['style_enc_state_dict']

from collections import OrderedDict
new_state_dict = OrderedDict()

for key, value in state_dict.items():
    if key.startswith('module.'):
        clean_key = key[7:]
    else:
        clean_key = key
    new_state_dict[clean_key] = value

# 3. Load the cleaned state dict into your style encoder
style_enc.load_state_dict(new_state_dict)

def Score_Calc(photo1,photo2):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],  # Standard ImageNet normalization
            std=[0.229, 0.224, 0.225]
        )
    ])
    img1 = Image.open(photo1).convert('RGB')
    img2 = Image.open(photo2).convert('RGB')

    # Transform and add batch dimension [1, 3, 224, 224]
    tensor1 = transform(img1).unsqueeze(0).to(device)
    tensor2 = transform(img2).unsqueeze(0).to(device)

    # Run inference without calculating gradients
    with torch.no_grad():
        _,_,features1 = style_enc(tensor1)
        _,_,features2 = style_enc(tensor2)

        # Example Score Calculation: Cosine Similarity
        # Flatten features to 1D vectors for comparison
        f1_flat = features1.flatten()
        f2_flat = features2.flatten()

        # Compute cosine similarity
        similarity = torch.nn.functional.cosine_similarity(f1_flat, f2_flat, dim=0)

        # Convert PyTorch tensor to a standard Python float
        # Cosine similarity ranges from -1 to 1. Let's scale it 0 to 100 for your score field.
        score = (similarity.item() + 1) / 2 * 100

        return round(score, 2)


