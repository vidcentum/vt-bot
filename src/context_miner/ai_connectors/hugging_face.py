import logging
import torch
import transformers
from torch.utils.data import DataLoader
from transformers import AdamW, get_linear_schedule_with_warmup


class VtModelInfrastructure:
    """
        A class for managing the infrastructure and operations related to fine-tuning a pre-trained model using the
        Hugging Face Transformers library.

        Attributes:
            model_name (str): The name or path of the pre-trained model to be used.
            model (AutoModelForSequenceClassification): The instantiated model for fine-tuning.
            tokenizer (AutoTokenizer): The tokenizer associated with the model.
            logger (Logger): The logger for logging messages.
            num_epochs (int): The number of epochs for fine-tuning.
            batch_size (int): The batch size for training.

        Methods:
        instantiate_model(): Instantiate the pre-trained model and tokenizer.
        preprocess_data(data, labels): Preprocess the input data and labels for fine-tuning.
        fine_tune_model(dataset): Fine-tune the model using the provided dataset.
        store_model(model_path): Store the fine-tuned model and tokenizer to the specified path.

        """
    def __init__(self, model_name, num_epochs, batch_size):
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.logger = logging.getLogger(__name__)
        self.num_epochs = num_epochs
        self.batch_size = batch_size

    def instantiate_model(self):

        #Instantiate the model and tokenizer using the specified model name.

        self.logger.info(f"Instantiating model: {self.model_name}")
        try:
            # Load the pre-trained model for sequence classification
            self.model = transformers.AutoModelForSequenceClassification.from_pretrained(self.model_name, num_labels=2)

            # Load the tokenizer
            self.tokenizer = transformers.AutoTokenizer.from_pretrained(self.model_name)
        except OSError:
            self.logger.error(f"Model {self.model_name} not found.")
            raise
        except Exception as e:
            self.logger.error(f"Error while instantiating model: {e}")
            raise
        self.logger.info("Model instantiation completed.")

    def preprocess_data(self, data, labels):

        #Preprocess the input data and labels for fine-tuning.

        self.logger.info("Preprocessing data...")
        try:
            # Tokenize and encode the input data and labels
            encoded_data = self.tokenizer.batch_encode_plus(
                data,
                padding=True,
                truncation=True,
                max_length=512,
                return_tensors="pt"
            )
            input_ids = encoded_data["input_ids"]
            attention_mask = encoded_data["attention_mask"]
            labels = torch.tensor(labels)

            # Create a TensorDataset from the input IDs, attention masks, and labels
            dataset = torch.utils.data.TensorDataset(input_ids, attention_mask, labels)
        except Exception as e:
            self.logger.error(f"Error during data preprocessing: {e}")
            raise
        self.logger.info("Data preprocessing completed.")
        return dataset

    def fine_tune_model(self, dataset):

        #Fine-tune the model using the provided dataset.

        self.logger.info("Fine-tuning model...")

        # Create a data loader for training batches
        train_dataloader = DataLoader(dataset, batch_size=self.batch_size, shuffle=True)

        # Set up the optimizer and scheduler
        optimizer = AdamW(self.model.parameters(), lr=2e-5, eps=1e-8)
        total_steps = len(train_dataloader) * self.num_epochs
        scheduler = get_linear_schedule_with_warmup(optimizer, num_warmup_steps=0, num_training_steps=total_steps)

        # Move the model to the appropriate device (CPU or GPU)
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(device)

        # Set the model in training mode
        self.model.train()

        # Iterate over the dataset for the specified number of epochs
        for epoch in range(self.num_epochs):
            total_loss = 0

            # Iterate over each batch in the dataloader
            for batch in train_dataloader:
                # Move the batch to the device
                batch = tuple(t.to(device) for t in batch)

                # Unpack the batch
                inputs = {"input_ids": batch[0],
                          "attention_mask": batch[1],
                          "labels": batch[2]}

                # Zero the gradients
                optimizer.zero_grad()

                # Forward pass
                outputs = self.model(**inputs)
                loss = outputs.loss
                total_loss += loss.item()

                # Backward pass and gradient clipping
                loss.backward()
                torch.nn.utils.clip_grad_norm_(self.model.parameters(), 1.0)

                # Update model parameters
                optimizer.step()
                scheduler.step()

            # Compute average loss for the epoch
            average_loss = total_loss / len(train_dataloader)
            self.logger.info(f"Epoch {epoch + 1}/{self.num_epochs} - Average Loss: {average_loss:.4f}")

        self.logger.info("Fine-tuning completed.")

    def store_model(self, model_path):

        #Store the fine-tuned model and tokenizer to the specified path.

        self.logger.info(f"Storing model to: {model_path}")
        try:
            # Save the fine-tuned model and tokenizer
            self.model.save_pretrained(model_path)
            self.tokenizer.save_pretrained(model_path)
        except Exception as e:
            self.logger.error(f"Error while storing model: {e}")
            raise
        self.logger.info("Model storage completed.")
